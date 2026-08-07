# 🌿 Smart Crop Doctor

<div align="center">

# 🌱 AI-Powered Plant Disease Detection System

### Deep Learning | Computer Vision | Flask | TensorFlow | MobileNetV2

Detect plant diseases instantly from leaf images using a deep learning model trained on the PlantVillage dataset.

---

</div>

## 📌 Overview

**Smart Crop Doctor** is an AI-powered web application that detects plant diseases from leaf images using **Transfer Learning with MobileNetV2**.

The application enables users to upload a crop leaf image and receive an instant disease prediction along with disease information. It combines **Computer Vision**, **Deep Learning**, and a **Flask-based web interface** to provide an easy-to-use solution for crop disease diagnosis.

This project demonstrates the practical application of Artificial Intelligence in agriculture, helping improve crop monitoring and disease management.

---

# ✨ Features

- 🌱 Plant Disease Detection
- 🧠 Deep Learning Image Classification
- 🚀 Transfer Learning using MobileNetV2
- 📷 Upload Leaf Images
- ⚡ Fast Disease Prediction
- 📋 Disease Information Display
- 💻 Flask Web Application
- 📱 Responsive User Interface
- 🎯 TensorFlow & Keras Implementation

---

# 🧠 Deep Learning Model

The project uses **Transfer Learning** with **MobileNetV2**, a lightweight and efficient convolutional neural network architecture designed for image classification.

### Model Components

- TensorFlow
- Keras
- MobileNetV2
- Convolutional Neural Network (CNN)
- Data Augmentation
- Transfer Learning

The model is trained on the **PlantVillage Dataset** to classify plant diseases from leaf images.

---

# 🛠 Tech Stack

| Category | Technology |
|-----------|------------|
| Programming Language | Python |
| Deep Learning | TensorFlow |
| Framework | Keras |
| Model | MobileNetV2 |
| Web Framework | Flask |
| Frontend | HTML, CSS, JavaScript |
| Computer Vision | OpenCV |
| Dataset | PlantVillage |
| Notebook | Jupyter Notebook |

---

# 📂 Project Structure

```text
smart-crop-doctor
│
├── static
│   ├── css
│   ├── js
│   ├── dashboard.png
│   ├── prediction.png
│   └── strawberry-plant-leaf-spot.jpg
│
├── templates
│   ├── base.html
│   └── index.html
│
├── app.py
├── train.py
├── model_utils.py
├── gradcam_utils.py
├── disease_info.py
├── crop_disease_detection.ipynb
├── requirements.txt
├── README.md
├── Procfile
└── .gitignore
```

---

# 🚀 Installation

## Clone Repository

```bash
git clone https://github.com/bnithish47/smart-crop-doctor.git
```

## Navigate to Project

```bash
cd smart-crop-doctor
```

## Install Dependencies

```bash
pip install -r requirements.txt
```

## Run the Flask Application

```bash
python app.py
```

---

# 📸 Project Screenshots

## 🏠 Home Page

![Dashboard](static/dashboard.png)

---

## 🌱 Disease Prediction

![Prediction](static/prediction.png)

---

# ⚙️ How It Works

1. Upload a crop leaf image.
2. The image is preprocessed.
3. MobileNetV2 extracts image features.
4. The trained CNN predicts the disease.
5. The application displays the predicted disease and related information.

---

# 📈 Results

- Successfully trained a MobileNetV2-based deep learning model.
- Built a Flask web application for disease prediction.
- Classified crop diseases from uploaded leaf images.
- Applied Transfer Learning for improved prediction performance.
- Demonstrated the practical use of AI in agriculture.

---

# 🔮 Future Enhancements

- 🌍 Support more crop species
- 📱 Mobile Application
- 🌐 Multi-language Support
- 📊 Prediction History Dashboard
- 🤖 Disease Treatment Recommendation
- ☁ Cloud Deployment
- 📈 Model Performance Monitoring

---

# 👨‍💻 Author

## **B. Nithish Kumar**

**Information Science and Engineering Student**

JSS Science and Technology University, Mysuru

Interested in:

- Artificial Intelligence
- Deep Learning
- Computer Vision
- Software Development

---

# ⭐ Support

If you found this project useful,

**⭐ Star this repository!**

---

# 📜 License

This project is licensed under the **MIT License**.