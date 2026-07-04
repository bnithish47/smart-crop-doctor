"""
Smart Crop Doctor - GradCAM Visualization
Generates heatmaps showing which regions of the leaf image
the model focuses on when making its disease prediction.
"""

import os
import uuid
import numpy as np
import tensorflow as tf
from tensorflow.keras import backend as K
from PIL import Image
from matplotlib import cm

# Directory for saving GradCAM heatmap images
GRADCAM_DIR = os.path.join('static', 'gradcam')


def _ensure_dir():
    """Ensure the GradCAM output directory exists."""
    os.makedirs(GRADCAM_DIR, exist_ok=True)


def _get_last_conv_layer_name(model):
    """
    Find the name of the last convolutional layer in the model.

    Iterates through all layers and returns the last Conv2D layer name.
    Checks both tf.keras.layers.Conv2D and keras.layers.Conv2D for Keras 3 compatibility.
    """
    last_conv_name = None
    for layer in model.layers:
        # Support both Keras 2 (tf.keras) and Keras 3 namespaces
        is_conv = (
            isinstance(layer, tf.keras.layers.Conv2D)
            or (hasattr(tf.keras.layers, "Convolution2D") and isinstance(layer, tf.keras.layers.Convolution2D))
        )
        if is_conv:
            last_conv_name = layer.name
    return last_conv_name


def compute_gradcam_heatmap(model, img_array, class_idx=None):
    """
    Compute GradCAM heatmap for a given image and model.

    Args:
        model: Loaded Keras model (Functional / Sequential).
        img_array: Preprocessed image array with shape (1, 224, 224, 3).
        class_idx: Target class index. If None, uses the predicted class.

    Returns:
        heatmap: 2D numpy array (float) normalized to [0, 1].
        predicted_class_idx: The class index the heatmap was computed for.
    """
    last_conv_name = _get_last_conv_layer_name(model)
    if last_conv_name is None:
        raise ValueError("No Conv2D layer found in model — cannot compute GradCAM.")

    # Build a sub-model that outputs both the final prediction and the
    # activations of the last convolutional layer.
    grad_model = tf.keras.models.Model(
        inputs=model.inputs,
        outputs=[
            model.output,
            model.get_layer(last_conv_name).output,
        ],
    )

    # Record gradients for the target class
    with tf.GradientTape() as tape:
        predictions, conv_output = grad_model(img_array, training=False)
        if class_idx is None:
            class_idx = tf.argmax(predictions[0])
        class_score = predictions[:, class_idx]

    # Gradients of the class score w.r.t. the feature maps
    grads = tape.gradient(class_score, conv_output)

    # Global-average-pool the gradients over the spatial dimensions
    pooled_grads = tf.reduce_mean(grads, axis=(1, 2))

    # Weight the feature maps by the pooled gradients
    conv_output = conv_output[0]
    pooled_grads = pooled_grads[0]

    heatmap = tf.reduce_sum(
        tf.multiply(pooled_grads, conv_output), axis=-1
    )

    # ReLU + normalise
    heatmap = tf.maximum(heatmap, 0)
    heatmap = heatmap / (tf.reduce_max(heatmap) + K.epsilon())

    return heatmap.numpy(), int(class_idx)


def _overlay_heatmap(img_path, heatmap, output_path, alpha=0.45):
    """
    Resize the heatmap to match the original image dimensions,
    apply a jet colormap, and blend it with the original image.

    Args:
        img_path: Path to the original leaf image.
        heatmap: 2D numpy heatmap (values in [0, 1]).
        output_path: Where to save the overlaid image.
        alpha: Opacity of the heatmap overlay (0 = none, 1 = full).
    """
    original = Image.open(img_path).convert("RGB")
    width, height = original.size

    # Resize heatmap to match image size
    heatmap_img = Image.fromarray(np.uint8(255 * heatmap)).resize(
        (width, height), Image.BILINEAR
    )
    heatmap_resized = np.array(heatmap_img) / 255.0

    # Apply jet colormap (matplotlib returns RGBA, keep only RGB)
    colored = (cm.jet(heatmap_resized)[:, :, :3] * 255).astype(np.uint8)
    heatmap_overlay = Image.fromarray(colored)

    # Blend with original image
    blended = Image.blend(original, heatmap_overlay, alpha)
    blended.save(output_path, "PNG")


def generate_gradcam(model, img_path, img_array, class_name, class_labels):
    """
    Generate GradCAM visualization for a model prediction.

    Avoids duplicate image preprocessing by accepting the already-preprocessed
    ``img_array`` from the caller.

    Args:
        model: Loaded Keras model.
        img_path: Path to the uploaded leaf image (used for overlay sizing).
        img_array: Preprocessed image array of shape (1, 224, 224, 3).
        class_name: Predicted class string (used to look up the class index).
        class_labels: List of all class label strings (CLASS_LABELS).

    Returns:
        URL path of the saved heatmap image, or None on failure.
    """
    _ensure_dir()

    # Resolve the class index from the label list
    class_idx = None
    if class_name in class_labels:
        class_idx = class_labels.index(class_name)

    # Compute heatmap
    heatmap, _ = compute_gradcam_heatmap(model, img_array, class_idx)

    # Save the overlay
    filename = f"gradcam_{uuid.uuid4().hex[:12]}.png"
    output_path = os.path.join(GRADCAM_DIR, filename)
    _overlay_heatmap(img_path, heatmap, output_path)

    # Return path relative to the Flask static folder
    return f"static/gradcam/{filename}"
