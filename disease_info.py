"""
Smart Crop Doctor - PlantVillage Disease Database
Comprehensive information about all 38 PlantVillage classes including:
descriptions, symptoms, causes, prevention methods, and treatments.
"""

DISEASE_INFO = {
    "Apple___Apple_scab": {
        "crop_name": "Apple",
        "disease_name": "Apple Scab",
        "description": "Apple scab is a fungal disease caused by Venturia inaequalis that affects apple trees worldwide. It is one of the most serious diseases of apple and causes significant economic losses.",
        "symptoms": "Olive-green to brown spots on leaves and fruit. Leaves may become twisted and puckered. Infected fruit develop dark, scabby lesions that can crack and distort growth.",
        "causes": "Caused by the fungus Venturia inaequalis. The disease overwinters on infected leaves on the ground. Spring rains release spores that infect new growth. Cool, wet weather in spring promotes disease development.",
        "prevention": "Plant resistant apple varieties. Rake and destroy fallen leaves in autumn. Prune trees to improve air circulation. Apply dormant spray in early spring. Maintain proper tree spacing.",
        "treatment": "Apply fungicides containing copper, sulfur, or myclobutanil at green tip through petal fall. Remove and destroy infected leaves and fruit. Use lime-sulfur sprays during dormant season. Organic options include neem oil and potassium bicarbonate."
    },
    "Apple___Black_rot": {
        "crop_name": "Apple",
        "disease_name": "Black Rot",
        "description": "Black rot is a fungal disease caused by Botryosphaeria obtusa that affects apple trees. It can cause significant damage to fruit, leaves, and limbs.",
        "symptoms": "Frogeye leaf spots (purple border with brown center). Black, rotted areas on fruit that may mummify. Cankers on branches with sunken, dark bark. Fruit may turn entirely black and shrivel.",
        "causes": "Caused by the fungus Botryosphaeria obtusa. The fungus overwinters in cankers and mummified fruit. Spores spread by wind and rain during spring and summer. Warm, humid weather favors disease.",
        "prevention": "Prune out and destroy dead or diseased wood. Remove mummified fruit from trees. Maintain tree vigor through proper fertilization and watering. Avoid wounding trees during cultivation.",
        "treatment": "Remove and destroy infected fruit and branches. Apply protective fungicides from pink stage through harvest. Use captan or thiophanate-methyl fungicides. Copper-based sprays can help manage the disease."
    },
    "Apple___Cedar_apple_rust": {
        "crop_name": "Apple",
        "disease_name": "Cedar Apple Rust",
        "description": "Cedar apple rust is a fungal disease caused by Gymnosporangium juniperi-virginianae that requires both apple and cedar (juniper) hosts to complete its life cycle.",
        "symptoms": "Bright yellow-orange spots on apple leaves that develop black dots. Lesions on fruit that can deform them. On cedar trees, brownish-green galls form that produce orange, jelly-like tendrils in spring.",
        "causes": "Caused by the fungus Gymnosporangium juniperi-virginianae. Requires both apple and cedar hosts. Spores from cedar galls infect apple in spring. Spores from apple infect cedar in summer. Rain and wind spread the fungus.",
        "prevention": "Plant resistant apple varieties. Remove nearby cedar trees within 2-3 miles if practical. Maintain proper tree spacing for air circulation. Monitor during wet spring weather.",
        "treatment": "Apply fungicides from pink stage through petal fall. Use myclobutanil or mancozeb. Remove cedar galls during winter pruning. Copper fungicides can provide some protection."
    },
    "Apple___healthy": {
        "crop_name": "Apple",
        "disease_name": "Healthy",
        "description": "Your apple plant appears healthy with no signs of disease. Regular monitoring and preventive care are recommended to maintain plant health.",
        "symptoms": "No visible symptoms of disease. Leaves are green and vigorous. Fruit develops normally. No lesions, spots, or abnormal growth patterns.",
        "causes": "No disease detected. Good growing conditions and proper care have kept the plant healthy.",
        "prevention": "Continue regular monitoring. Maintain proper watering and fertilization schedule. Prune annually during dormant season. Keep area clean of fallen debris. Practice crop rotation if applicable.",
        "treatment": "No treatment required. Continue with regular plant care routine."
    },
    "Blueberry___healthy": {
        "crop_name": "Blueberry",
        "disease_name": "Healthy",
        "description": "Your blueberry plant is healthy and thriving. Continue with proper care including acidic soil maintenance and regular monitoring.",
        "symptoms": "No visible disease symptoms. Leaves are green and healthy. Normal growth and development. Good fruit production expected.",
        "causes": "No disease detected. Proper soil pH (4.5-5.5) and good growing conditions.",
        "prevention": "Maintain soil pH between 4.5-5.5. Ensure proper drainage. Mulch with pine bark or peat moss. Prune annually to remove old canes. Monitor for pests regularly.",
        "treatment": "No treatment needed. Continue with regular care routine."
    },
    "Cherry_(including_sour)___Powdery_mildew": {
        "crop_name": "Cherry",
        "disease_name": "Powdery Mildew",
        "description": "Powdery mildew is a fungal disease caused by Podosphaera clandestina that affects cherry trees, causing white powdery growth on leaves and potentially reducing fruit quality.",
        "symptoms": "White to gray powdery coating on leaves, young shoots, and fruit. Leaves may curl, twist, or become distorted. Infected fruit may crack or develop russeting. Premature leaf drop in severe cases.",
        "causes": "Caused by the fungus Podosphaera clandestina. High humidity (but not wet leaves) favors disease. Moderate temperatures (60-80°F). Dense canopy reduces air circulation. Over-fertilization with nitrogen increases susceptibility.",
        "prevention": "Plant resistant varieties. Prune for good air circulation. Avoid overhead watering. Space trees properly. Apply sulfur dust preventatively. Avoid excessive nitrogen fertilization.",
        "treatment": "Apply sulfur-based fungicides or potassium bicarbonate. Use horticultural oil sprays. Myclobutanil or trifloxystrobin fungicides are effective. Remove and destroy infected plant parts. Organic options include neem oil and baking soda solution."
    },
    "Cherry_(including_sour)___healthy": {
        "crop_name": "Cherry",
        "disease_name": "Healthy",
        "description": "Your cherry tree appears healthy with no signs of disease. Continue regular care and monitoring to maintain plant health.",
        "symptoms": "No symptoms of disease. Leaves are green and vigorous. Normal fruit development. Healthy growth patterns.",
        "causes": "No disease detected. Good growing conditions and proper care.",
        "prevention": "Continue regular monitoring. Prune annually. Maintain proper soil drainage. Apply dormant spray in winter. Clean up fallen fruit and leaves.",
        "treatment": "No treatment required. Continue with regular care routine."
    },
    "Corn_(maize)___Cercospora_leaf_spot Gray_leaf_spot": {
        "crop_name": "Corn (Maize)",
        "disease_name": "Cercospora Leaf Spot / Gray Leaf Spot",
        "description": "Gray leaf spot is a fungal disease caused by Cercospora zeae-maydis that affects corn. It is one of the most economically significant foliar diseases of corn worldwide.",
        "symptoms": "Small, necrotic spots with gray to tan centers and brown borders. Lesions enlarge into rectangular shapes parallel to leaf veins. Severe infection causes leaf blighting. Reduces photosynthetic area significantly.",
        "causes": "Caused by the fungus Cercospora zeae-maydis. High humidity and warm temperatures (75-85°F). Continuous corn cropping. Conservation tillage (no-till) where residue remains on surface. Extended periods of leaf wetness.",
        "prevention": "Plant resistant hybrids. Rotate with non-host crops (soybeans, wheat). Till to bury crop residue. Maintain balanced soil fertility. Reduce plant density for better air movement.",
        "treatment": "Apply fungicides (strobilurins, triazoles) at VT-R1 growth stage. Use azoxystrobin, pyraclostrobin, or propiconazole. Consider aerial application in severe cases. Follow fungicide resistance management guidelines."
    },
    "Corn_(maize)___Common_rust_": {
        "crop_name": "Corn (Maize)",
        "disease_name": "Common Rust",
        "description": "Common rust is a fungal disease caused by Puccinia sorghi that affects corn. While typically less damaging than southern rust, severe infections can reduce yield.",
        "symptoms": "Small, cinnamon-brown pustules (uredinia) on both upper and lower leaf surfaces. Pustules rupture to release reddish-brown spores. Lesions can coalesce in severe infections. Leaves may die prematurely.",
        "causes": "Caused by the fungus Puccinia sorghi. Spores are wind-borne from southern regions. Cool to moderate temperatures (60-77°F). High humidity and morning dew. Late-planted corn is more susceptible.",
        "prevention": "Plant resistant hybrids with specific rust resistance genes. Avoid late planting. Monitor regional rust forecasts. Maintain good crop nutrition.",
        "treatment": "Apply fungicides when rust appears before tasseling. Use triazole or strobilurin fungicides. Consider treatment if 50% of plants are infected before silking. Follow recommended application rates."
    },
    "Corn_(maize)___Northern_Leaf_Blight": {
        "crop_name": "Corn (Maize)",
        "disease_name": "Northern Leaf Blight",
        "description": "Northern corn leaf blight (NCLB) is a fungal disease caused by Exserohilum turcicum that affects corn. It is a significant foliar disease in humid corn-growing regions.",
        "symptoms": "Long, elliptical, gray-green to tan lesions (cigar-shaped) that develop parallel to leaf veins. Lesions can reach 1-6 inches in length. Severe infection causes blighting of leaves. Reduces grain fill and yield.",
        "causes": "Caused by the fungus Exserohilum turcicum. Cool to moderate temperatures (64-80°F). High humidity and prolonged leaf wetness. Continuous corn production. Conservation tillage with surface residue.",
        "prevention": "Plant resistant hybrids. Rotate crops with soybeans or small grains. Bury crop residue through tillage. Monitor fields regularly during favorable weather. Use certified disease-free seed.",
        "treatment": "Apply fungicides at or before tasseling. Use products containing azoxystrobin, propiconazole, or pyraclostrobin. Follow up with a second application if conditions remain favorable. Rotate fungicide modes of action."
    },
    "Corn_(maize)___healthy": {
        "crop_name": "Corn (Maize)",
        "disease_name": "Healthy",
        "description": "Your corn plant appears healthy with no signs of disease. Continue with proper crop management practices.",
        "symptoms": "No disease symptoms. Green, healthy leaves. Normal growth and development. Good stalk strength and ear development expected.",
        "causes": "No disease detected. Good growing conditions and proper management.",
        "prevention": "Continue regular scouting. Maintain balanced fertility. Practice crop rotation. Use certified seed. Monitor for pests and diseases regularly.",
        "treatment": "No treatment required. Continue with standard crop management."
    },
    "Grape___Black_rot": {
        "crop_name": "Grape",
        "disease_name": "Black Rot",
        "description": "Black rot is a fungal disease caused by Guignardia bidwellii that affects grapevines. It is one of the most damaging diseases of grapes in warm, humid regions.",
        "symptoms": "Circular, tan leaf spots with dark borders (frogeye lesions). Fruit develop brown spots that enlarge and turn fruit into black, shriveled mummies. Shoot cankers form on young growth.",
        "causes": "Caused by the fungus Guignardia bidwellii. Warm, wet weather (80-85°F). Prolonged leaf wetness (6+ hours). Mummified fruit overwinter as source of infection. Rain splash spreads spores.",
        "prevention": "Remove and destroy mummified fruit and infected canes. Prune for good air circulation. Keep trellis system open. Use drip irrigation instead of overhead. Apply dormant spray in early spring.",
        "treatment": "Apply fungicides from shoot growth through fruit set. Use mancozeb, captan, or myclobutanil. Continue applications every 10-14 days in wet weather. Remove infected clusters promptly."
    },
    "Grape___Esca_(Black_Measles)": {
        "crop_name": "Grape",
        "disease_name": "Esca (Black Measles)",
        "description": "Esca is a complex fungal disease caused by several fungi including Phaeoacremonium aleophilum and Phaeomoniella chlamydospora. It affects grapevines causing decline and fruit damage.",
        "symptoms": "Interveinal chlorosis and necrosis on leaves (tiger-stripe pattern). Dark purple to black spots on berries (black measles). Internal wood decay with dark streaking. Slow vine decline over several years.",
        "causes": "Caused by a complex of wood-rotting fungi. Infection occurs through pruning wounds. Warm climates with dry summers favor disease. Older vines (10+ years) more susceptible. Stress factors increase vulnerability.",
        "prevention": "Protect pruning wounds with fungicide paste. Prune during dry weather. Remove and destroy infected vines. Avoid excessive nitrogen fertilization. Maintain vine vigor through balanced irrigation.",
        "treatment": "No curative treatment once symptoms appear. Remove infected cordons or renew infected vines. Apply fungicide wound protectants after pruning. Biological controls (Trichoderma) show promise for prevention."
    },
    "Grape___Leaf_blight_(Isariopsis_Leaf_Spot)": {
        "crop_name": "Grape",
        "disease_name": "Leaf Blight (Isariopsis Leaf Spot)",
        "description": "Isariopsis leaf spot is a fungal disease caused by Pseudocercospora vitis that affects grapevines, primarily during late summer and fall.",
        "symptoms": "Angular, brown to dark brown spots on leaves, often along veins. Spots may coalesce to form large blighted areas. Premature leaf drop in severe cases. Defoliation weakens vines and affects fruit ripening.",
        "causes": "Caused by the fungus Pseudocercospora vitis. Warm, humid weather. Late summer rains. Poor air circulation in dense canopies. Overhead irrigation prolongs leaf wetness.",
        "prevention": "Prune for open canopy and good air circulation. Remove and destroy fallen infected leaves. Avoid overhead irrigation. Maintain proper vine spacing. Trellis vines properly.",
        "treatment": "Apply fungicides containing mancozeb, captan, or copper. Begin applications at first sign of disease. Repeat every 7-14 days in wet weather. Remove severely infected leaves from canopy."
    },
    "Grape___healthy": {
        "crop_name": "Grape",
        "disease_name": "Healthy",
        "description": "Your grapevine is healthy with no signs of disease. Continue with good vineyard management practices.",
        "symptoms": "No disease symptoms. Green, healthy leaves. Normal growth and development. Good fruit development expected.",
        "causes": "No disease detected. Good growing conditions and proper vineyard management.",
        "prevention": "Continue regular monitoring. Prune annually during dormancy. Maintain balanced nutrition. Practice good canopy management. Monitor weather conditions for disease risk.",
        "treatment": "No treatment required. Continue with standard vineyard care."
    },
    "Orange___Haunglongbing_(Citrus_greening)": {
        "crop_name": "Orange",
        "disease_name": "Huanglongbing (Citrus Greening)",
        "description": "Huanglongbing (HLB), also known as citrus greening, is a devastating bacterial disease caused by Candidatus Liberibacter asiaticus. It is the most serious citrus disease worldwide.",
        "symptoms": "Yellow shoots and asymmetric leaf chlorosis. Blotchy mottling of leaves. Small, lopsided, green-colored fruit that fails to ripen properly. Premature fruit drop. Bitter, poor-quality juice. Tree decline and death.",
        "causes": "Caused by the bacterium Candidatus Liberibacter asiaticus. Transmitted by Asian citrus psyllid (Diaphorina citri). Grafting with infected budwood. No cure exists once tree is infected. Long latent period before symptoms appear.",
        "prevention": "Use certified disease-free nursery stock. Control Asian citrus psyllid populations. Remove infected trees promptly. Implement area-wide management programs. Quarantine regulations to prevent spread.",
        "treatment": "No cure available. Manage psyllid populations with insecticides. Remove and destroy infected trees. Foliar nutrient sprays can prolong productivity. Consider replacing with tolerant varieties. Research into thermotherapy and antimicrobials shows promise."
    },
    "Peach___Bacterial_spot": {
        "crop_name": "Peach",
        "disease_name": "Bacterial Spot",
        "description": "Bacterial spot is a serious bacterial disease caused by Xanthomonas arboricola pv. pruni that affects stone fruits including peach, nectarine, and plum.",
        "symptoms": "Small, angular water-soaked spots on leaves that turn dark purple to black. Shot-hole appearance as lesions fall out. Fruit develop sunken, cracked lesions with dark margins. Twig cankers form on young branches.",
        "causes": "Caused by the bacterium Xanthomonas arboricola pv. pruni. Spread by rain splash and wind. Warm, wet spring weather favors infection. Bacteria overwinter in buds and cankers. Susceptible varieties are highly impacted.",
        "prevention": "Plant resistant varieties when possible. Avoid overhead irrigation. Apply copper-based dormant sprays. Maintain proper tree nutrition. Prune to improve air circulation. Protect from frost damage.",
        "treatment": "Apply copper-based bactericides during dormant season. Use oxytetracycline or streptomycin during growing season. Remove and destroy severely infected fruit and branches. Combine with cultural practices for best control."
    },
    "Peach___healthy": {
        "crop_name": "Peach",
        "disease_name": "Healthy",
        "description": "Your peach tree appears healthy with no signs of disease. Continue with proper orchard management.",
        "symptoms": "No disease symptoms. Green, healthy leaves. Normal growth and fruit development. Good tree vigor.",
        "causes": "No disease detected. Proper care and favorable growing conditions.",
        "prevention": "Continue regular monitoring. Prune annually in late winter. Maintain balanced fertilization. Apply dormant spray. Thin fruit for better quality. Monitor for pests.",
        "treatment": "No treatment required. Continue with regular care routine."
    },
    "Pepper,_bell___Bacterial_spot": {
        "crop_name": "Bell Pepper",
        "disease_name": "Bacterial Spot",
        "description": "Bacterial spot is a serious bacterial disease caused by Xanthomonas campestris pv. vesicatoria that affects peppers and tomatoes, causing significant yield losses.",
        "symptoms": "Small, water-soaked spots on leaves that turn brown to black. Spots may have yellow halos. Leaves may yellow and drop prematurely. Raised, scabby lesions on fruit. Defoliation reduces yield and sun-exposes fruit.",
        "causes": "Caused by the bacterium Xanthomonas campestris pv. vesicatoria. Spread by rain splash, irrigation, and contaminated tools. Warm, humid conditions favor disease. Bacteria survive in seed and plant debris.",
        "prevention": "Use certified disease-free seed. Rotate with non-host crops for 2+ years. Avoid overhead irrigation. Use drip irrigation. Remove infected plant debris. Practice field sanitation. Use resistant varieties when available.",
        "treatment": "Apply copper-based bactericides preventatively. Use copper + mancozeb combinations. Streptomycin can be used in some regions. Remove severely infected plants. Maintain proper plant spacing for air circulation."
    },
    "Pepper,_bell___healthy": {
        "crop_name": "Bell Pepper",
        "disease_name": "Healthy",
        "description": "Your bell pepper plant is healthy with no signs of disease. Continue with good cultural practices.",
        "symptoms": "No disease symptoms. Green, healthy leaves and stems. Normal growth and development. Good fruit set expected.",
        "causes": "No disease detected. Good growing conditions and proper management.",
        "prevention": "Continue regular monitoring. Maintain consistent watering. Use balanced fertilization. Practice crop rotation. Maintain proper spacing. Monitor for common pests.",
        "treatment": "No treatment required. Continue with regular care."
    },
    "Potato___Early_blight": {
        "crop_name": "Potato",
        "disease_name": "Early Blight",
        "description": "Early blight is a fungal disease caused by Alternaria solani that affects potatoes and tomatoes. It is one of the most common foliar diseases of potatoes worldwide.",
        "symptoms": "Small, dark spots on lower leaves that enlarge into target-like concentric rings. Yellowing of tissue around lesions. Defoliation progresses upward from lower leaves. Tuber infection causes dark, sunken lesions.",
        "causes": "Caused by the fungus Alternaria solani. Warm temperatures (75-85°F) with alternating wet and dry periods. Plant stress from poor nutrition or inadequate irrigation. Spores survive in plant debris and soil.",
        "prevention": "Use certified disease-free seed potatoes. Rotate crops (3+ years without solanaceous crops). Maintain proper plant nutrition. Avoid overhead irrigation. Use resistant varieties when available.",
        "treatment": "Apply fungicides preventatively (chlorothalonil, mancozeb, or azoxystrobin). Begin applications when plants are 6-8 inches tall. Repeat every 7-14 days. Use products with different modes of action to prevent resistance."
    },
    "Potato___Late_blight": {
        "crop_name": "Potato",
        "disease_name": "Late Blight",
        "description": "Late blight is a devastating disease caused by Phytophthora infestans, the same pathogen that caused the Irish Potato Famine. It is one of the most destructive plant diseases.",
        "symptoms": "Water-soaked, pale green lesions on leaves that rapidly enlarge and turn brown to black. White fungal growth on leaf undersides in moist conditions. Brown, firm rot on tubers. Entire plants can collapse within days.",
        "causes": "Caused by the oomycete Phytophthora infestans. Cool, wet weather (60-70°F, high humidity). Spreads rapidly through rain and wind. Spores can travel long distances. Survives in infected tubers and volunteer plants.",
        "prevention": "Use certified disease-free seed potatoes. Plant resistant varieties. Destroy volunteer potatoes and cull piles. Avoid overhead irrigation. Apply preventative fungicides before disease appears. Monitor weather forecasts for disease risk.",
        "treatment": "Apply protectant fungicides (chlorothalonil, mancozeb) preventatively. Use systemic fungicides (mefenoxam, dimethomorph) if disease appears. Remove and destroy infected plants immediately. Store tubers in cool, dry conditions."
    },
    "Potato___healthy": {
        "crop_name": "Potato",
        "disease_name": "Healthy",
        "description": "Your potato plant is healthy with no signs of disease. Continue with good crop management practices.",
        "symptoms": "No disease symptoms. Green, vigorous foliage. Normal growth and development. Good tuber development expected.",
        "causes": "No disease detected. Good growing conditions and proper management.",
        "prevention": "Continue regular scouting. Maintain proper hilling. Ensure adequate irrigation. Practice crop rotation. Use certified seed potatoes. Monitor for pests.",
        "treatment": "No treatment required. Continue with standard care."
    },
    "Raspberry___healthy": {
        "crop_name": "Raspberry",
        "disease_name": "Healthy",
        "description": "Your raspberry plant is healthy with no signs of disease. Continue with proper cane management practices.",
        "symptoms": "No disease symptoms. Green, healthy canes and leaves. Normal growth and fruit production. Good plant vigor.",
        "causes": "No disease detected. Good growing conditions and proper care.",
        "prevention": "Continue regular monitoring. Prune out old canes after fruiting. Maintain proper spacing for air circulation. Use drip irrigation. Apply mulch to control weeds. Monitor for common pests.",
        "treatment": "No treatment required. Continue with regular care routine."
    },
    "Soybean___healthy": {
        "crop_name": "Soybean",
        "disease_name": "Healthy",
        "description": "Your soybean plant is healthy with no signs of disease. Continue with good agronomic practices.",
        "symptoms": "No disease symptoms. Green, healthy leaves. Normal growth and development. Good pod set expected.",
        "causes": "No disease detected. Good growing conditions and proper management.",
        "prevention": "Continue regular field scouting. Practice crop rotation. Use certified disease-free seed. Maintain balanced soil fertility. Monitor for pests and diseases.",
        "treatment": "No treatment required. Continue with standard crop management."
    },
    "Squash___Powdery_mildew": {
        "crop_name": "Squash",
        "disease_name": "Powdery Mildew",
        "description": "Powdery mildew is a common fungal disease caused by Podosphaera xanthii that affects squash, pumpkins, and other cucurbits. It can significantly reduce yield and fruit quality.",
        "symptoms": "White to gray powdery coating on upper leaf surfaces. Leaves may yellow, brown, and die prematurely. Infected fruit may ripen prematurely or have poor flavor. Stems and petioles can also be affected.",
        "causes": "Caused by the fungus Podosphaera xanthii (also Erysiphe cichoracearum). High humidity with moderate temperatures (68-80°F). Dense plant canopy reduces air circulation. Shaded conditions favor disease development.",
        "prevention": "Plant resistant varieties. Space plants properly for air circulation. Avoid overhead watering. Use reflective mulches. Apply sulfur or potassium bicarbonate preventatively. Remove infected leaves early.",
        "treatment": "Apply sulfur-based fungicides, potassium bicarbonate, or neem oil. Use myclobutanil or trifloxystrobin for severe infections. Horticultural oil sprays can help. Remove severely infected plants. Baking soda solution (1 tsp/qt water) can provide some control."
    },
    "Strawberry___Leaf_scorch": {
        "crop_name": "Strawberry",
        "disease_name": "Leaf Scorch",
        "description": "Leaf scorch is a fungal disease caused by Diplocarpon earliana that affects strawberry plants, causing distinctive leaf spots and potentially reducing plant vigor.",
        "symptoms": "Small, purple to dark brown spots on leaf surfaces. Spots enlarge and merge, causing leaves to appear scorched or burned. Reddish-purple discoloration of leaf margins. Defoliation in severe cases.",
        "causes": "Caused by the fungus Diplocarpon earliana (anamorph Marssonina fragariae). Warm, wet weather with prolonged leaf wetness. Overhead irrigation. Overcrowded plantings. Infected plant material.",
        "prevention": "Plant disease-free runners. Space plants properly. Avoid overhead irrigation. Remove and destroy old leaves after harvest. Renovate beds annually. Use drip irrigation. Apply mulch to keep fruit clean.",
        "treatment": "Apply fungicides containing captan, thiram, or myclobutanil. Begin applications at flowering. Remove and destroy infected leaves. Maintain good weed control for air circulation."
    },
    "Strawberry___healthy": {
        "crop_name": "Strawberry",
        "disease_name": "Healthy",
        "description": "Your strawberry plant is healthy with no signs of disease. Continue with good care practices.",
        "symptoms": "No disease symptoms. Green, healthy leaves. Normal growth and development. Good fruit production expected.",
        "causes": "No disease detected. Good growing conditions and proper care.",
        "prevention": "Continue regular monitoring. Maintain proper bed renovation. Use drip irrigation. Apply mulch to keep fruit clean. Monitor for common pests. Renovate beds after harvest.",
        "treatment": "No treatment required. Continue with regular care routine."
    },
    "Tomato___Bacterial_spot": {
        "crop_name": "Tomato",
        "disease_name": "Bacterial Spot",
        "description": "Bacterial spot is a serious disease caused by Xanthomonas perforans that affects tomatoes. It can cause significant defoliation and fruit spotting, reducing yield and quality.",
        "symptoms": "Small, dark brown to black spots on leaves, often with yellow halos. Spots on green fruit appear as raised, scabby lesions. Defoliation from stem tips downward. Stems and petioles may develop dark lesions.",
        "causes": "Caused by the bacterium Xanthomonas perforans. Warm, wet weather and high humidity. Spread by rain splash, irrigation water, and contaminated tools. Bacteria survive on seed, plant debris, and volunteer plants.",
        "prevention": "Use disease-free seed and transplants. Rotate with non-host crops for 3+ years. Avoid overhead irrigation. Use copper bactericides preventatively. Remove crop debris after harvest.",
        "treatment": "Apply copper-based bactericides with mancozeb. Use streptomycin where available. Remove severely infected plants. Maintain proper plant spacing. Practice strict field sanitation."
    },
    "Tomato___Early_blight": {
        "crop_name": "Tomato",
        "disease_name": "Early Blight",
        "description": "Early blight is a common fungal disease caused by Alternaria solani that affects tomatoes. It is one of the most prevalent tomato diseases worldwide.",
        "symptoms": "Small, dark spots on lower leaves that develop into concentric ring patterns (target spots). Yellowing around lesions. Defoliation progresses upward from the bottom of the plant. Fruit infection near stem attachment.",
        "causes": "Caused by the fungus Alternaria solani. Warm, humid weather with rainfall. Plant stress from inadequate nutrition or irrigation. Spores survive in soil and plant debris. Overcrowding promotes disease.",
        "prevention": "Use disease-free transplants. Space plants for good air circulation. Mulch around plants to prevent soil splash. Stake or cage plants. Rotate crops for 3+ years. Water at base of plants.",
        "treatment": "Apply fungicides (chlorothalonil, mancozeb, copper) at first sign of disease. Remove infected lower leaves. Use neem oil or copper fungicides for organic control. Maintain consistent irrigation to reduce plant stress."
    },
    "Tomato___Late_blight": {
        "crop_name": "Tomato",
        "disease_name": "Late Blight",
        "description": "Late blight is a devastating disease caused by Phytophthora infestans that affects tomatoes. It can destroy entire plantings in favorable weather conditions.",
        "symptoms": "Large, water-soaked, pale green lesions on leaves that rapidly turn brown. White fuzzy growth on leaf undersides and stems. Firm, brown irregular spots on fruit. Rapid plant collapse in wet weather.",
        "causes": "Caused by the oomycete Phytophthora infestans. Cool, wet weather (60-72°F). Rain and high humidity. Spores travel long distances in wind. Survives on infected plant material.",
        "prevention": "Plant resistant varieties. Use disease-free transplants. Avoid overhead irrigation. Provide good air circulation. Monitor weather forecasts for disease risk. Remove volunteer tomatoes and potatoes.",
        "treatment": "Apply protectant fungicides (chlorothalonil, mancozeb) before disease appears. Use systemic fungicides (mefenoxam, dimethomorph) at first sign. Remove and destroy infected plants immediately. Do not compost infected material."
    },
    "Tomato___Leaf_Mold": {
        "crop_name": "Tomato",
        "disease_name": "Leaf Mold",
        "description": "Leaf mold is a fungal disease caused by Passalora fulva (formerly Fulvia fulva) that affects tomatoes, particularly in greenhouse and high-tunnel production.",
        "symptoms": "Pale green to yellowish spots on upper leaf surfaces. Velvety olive-green to grayish-purple mold growth on lower leaf surfaces. Leaves curl, wilt, and die prematurely. Reduced fruit set and quality.",
        "causes": "Caused by the fungus Passalora fulva. Very high humidity (85%+). Warm temperatures (72-78°F). Poor air circulation in greenhouses. Overcrowding of plants. High relative humidity for extended periods.",
        "prevention": "Increase air circulation and ventilation. Reduce humidity through heating and ventilation. Space plants properly. Use resistant varieties. Avoid overhead irrigation. Prune lower leaves for better airflow.",
        "treatment": "Apply fungicides at first sign (chlorothalonil, copper hydroxide). Reduce humidity immediately. Remove infected leaves. Use sulfur vaporization in greenhouses. Biological controls (Bacillus subtilis) can help prevent disease."
    },
    "Tomato___Septoria_leaf_spot": {
        "crop_name": "Tomato",
        "disease_name": "Septoria Leaf Spot",
        "description": "Septoria leaf spot is a common fungal disease caused by Septoria lycopersici that affects tomatoes. It can cause significant defoliation and yield loss.",
        "symptoms": "Small, circular spots with dark borders and gray centers on older leaves. Tiny black specks (pycnidia) visible in lesion centers. Leaves yellow, die, and drop prematurely. Defoliation progresses upward.",
        "causes": "Caused by the fungus Septoria lycopersici. Warm, wet weather with rainfall. Splashing water spreads spores. Survives on plant debris and solanaceous weeds. Overhead irrigation promotes disease.",
        "prevention": "Use disease-free transplants. Rotate crops for 3+ years. Avoid overhead irrigation. Mulch to prevent soil splash. Stake and prune for air circulation. Remove infected lower leaves promptly.",
        "treatment": "Apply fungicides (chlorothalonil, mancozeb, copper) at first sign. Remove and destroy infected leaves. Use neem oil for organic control. Maintain good weed control. Remove plant debris after harvest."
    },
    "Tomato___Spider_mites Two-spotted_spider_mite": {
        "crop_name": "Tomato",
        "disease_name": "Two-Spotted Spider Mite",
        "description": "Two-spotted spider mites (Tetranychus urticae) are tiny arachnids that infest tomatoes and many other crops. They cause significant damage by feeding on plant cells.",
        "symptoms": "Fine stippling (tiny yellow or white dots) on leaves. Leaves become bronzed or scorched in appearance. Fine webbing on undersides of leaves and between stems. Leaf drop and plant decline in severe infestations.",
        "causes": "Caused by the two-spotted spider mite (Tetranychus urticae). Hot, dry conditions favor rapid reproduction. Dusty conditions and water-stressed plants. Broad-spectrum insecticide use kills beneficial predators.",
        "prevention": "Maintain adequate soil moisture. Use reflective mulches. Avoid broad-spectrum insecticides that kill beneficial predators. Introduce predatory mites (Phytoseiulus persimilis). Keep dust down on pathways.",
        "treatment": "Apply insecticidal soaps or horticultural oils. Use miticides including abamectin or bifenazate for severe infestations. Release predatory insects (lacewings, ladybugs). Remove heavily infested plants. High-pressure water sprays can dislodge mites."
    },
    "Tomato___Target_Spot": {
        "crop_name": "Tomato",
        "disease_name": "Target Spot",
        "description": "Target spot is a fungal disease caused by Corynespora cassiicola that affects tomatoes. It causes distinctive target-like lesions on leaves, stems, and fruit.",
        "symptoms": "Small, dark brown spots that enlarge into concentric ring patterns (targets). Lesions on stems and petioles. Sunken, brown spots on fruit with concentric rings. Defoliation in severe cases.",
        "causes": "Caused by the fungus Corynespora cassiicola. Warm, wet weather with high humidity. Survives in plant debris and on alternate hosts. Spread by rain splash and wind. Overhead irrigation promotes disease.",
        "prevention": "Use disease-free seed and transplants. Rotate with non-host crops. Avoid overhead irrigation. Provide good air circulation through proper spacing and staking. Remove crop debris after harvest.",
        "treatment": "Apply fungicides preventatively (chlorothalonil, mancozeb). Use products containing azoxystrobin or difenoconazole for active infections. Remove and destroy infected plant material. Maintain good field sanitation."
    },
    "Tomato___Tomato_Yellow_Leaf_Curl_Virus": {
        "crop_name": "Tomato",
        "disease_name": "Tomato Yellow Leaf Curl Virus",
        "description": "Tomato yellow leaf curl virus (TYLCV) is a devastating viral disease transmitted by whiteflies. It causes severe stunting and yield loss in tomato production worldwide.",
        "symptoms": "Upward curling of leaf margins. Leaflets become smaller and yellow between veins. Plants are stunted with shortened internodes. Flowers may drop, reducing fruit set. Fruit is often small and unmarketable.",
        "causes": "Caused by Tomato yellow leaf curl virus (TYLCV), a begomovirus. Transmitted by whiteflies (Bemisia tabaci). Cannot be mechanically transmitted. Whiteflies acquire the virus from infected plants and spread it rapidly.",
        "prevention": "Use resistant tomato varieties. Control whitefly populations with insecticides and reflective mulches. Use insect-proof netting in greenhouses. Remove infected plants promptly. Plant barrier crops like corn or sunflowers.",
        "treatment": "No cure for infected plants. Remove and destroy all infected plants to reduce virus spread. Control whiteflies with appropriate insecticides. Use insecticidal soaps and neem oil for organic control. Maintain healthy plants to tolerate infection."
    },
    "Tomato___Tomato_mosaic_virus": {
        "crop_name": "Tomato",
        "disease_name": "Tomato Mosaic Virus",
        "description": "Tomato mosaic virus (ToMV) is a highly contagious viral disease that affects tomatoes and other solanaceous crops. It can cause significant yield reduction.",
        "symptoms": "Light and dark green mottling (mosaic) on leaves. Leaves may be distorted, stunted, or fern-like. Necrotic spots on leaves and stems. Fruit may develop internal browning and irregular ripening. Plant stunting in severe cases.",
        "causes": "Caused by Tomato mosaic virus (ToMV), a tobamovirus. Extremely stable and easily transmitted through contact. Contaminated tools, hands, and clothing spread the virus. Infected seeds can transmit to seedlings.",
        "prevention": "Use virus-free seed and transplants. Wash hands and tools with soap or milk before handling plants. Rotate crops and avoid solanaceous weeds. Use resistant varieties. Remove and destroy infected plants.",
        "treatment": "No cure for infected plants. Remove and destroy infected plants immediately to prevent spread. Disinfect tools and equipment with 10% bleach solution. Practice strict sanitation. Control weeds that may serve as virus reservoirs."
    },
    "Tomato___healthy": {
        "crop_name": "Tomato",
        "disease_name": "Healthy",
        "description": "Your tomato plant is healthy with no signs of disease. Continue with good cultural practices to maintain plant health.",
        "symptoms": "No disease symptoms. Green, vigorous foliage. Normal growth and development. Good fruit set expected.",
        "causes": "No disease detected. Good growing conditions and proper care.",
        "prevention": "Continue regular monitoring. Maintain consistent watering. Provide adequate nutrition. Stake and prune for air circulation. Mulch to prevent soil splash. Practice crop rotation.",
        "treatment": "No treatment required. Continue with regular plant care routine."
    }
}


def get_disease_info(class_name):
    """Get disease information for a given PlantVillage class name."""
    if class_name in DISEASE_INFO:
        return DISEASE_INFO[class_name]
    
    # If not found, try to parse from class name
    parts = class_name.split('___')
    if len(parts) == 2:
        crop = parts[0].replace('_', ' ').title()
        disease = parts[1].replace('_', ' ').title()
        return {
            "crop_name": crop,
            "disease_name": disease,
            "description": f"Information for {crop} - {disease} is being updated.",
            "symptoms": "Please refer to agricultural extension services for detailed symptom information.",
            "causes": "Please refer to agricultural extension services for detailed cause information.",
            "prevention": "General prevention includes crop rotation, proper spacing, and regular monitoring.",
            "treatment": "Please consult with local agricultural extension services for recommended treatments."
        }
    
    return {
        "crop_name": "Unknown",
        "disease_name": "Unknown",
        "description": "Disease information not available for this class.",
        "symptoms": "Information not available.",
        "causes": "Information not available.",
        "prevention": "Information not available.",
        "treatment": "Information not available."
    }
