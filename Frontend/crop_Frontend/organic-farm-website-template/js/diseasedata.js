const diseaseDatabase = {
    "Apple__Apple_scab": {
        symptoms: "Dark, sunken lesions on the fruit and leaves.",
        precautions: "Remove fallen leaves, use resistant varieties.",
        cure: "Use fungicides containing copper or sulfur."
    },
    "Apple__Black_rot": {
        symptoms: "Black, sunken lesions on fruit and leaves.",
        precautions: "Prune affected areas and remove fallen fruit.",
        cure: "Use fungicides like captan or thiophanate-methyl."
    },
    "Apple__Cedar_apple_rust": {
        symptoms: "Yellow to orange lesions on the upper side of leaves.",
        precautions: "Avoid overhead watering, and remove infected leaves.",
        cure: "Use fungicides like chlorothalonil."
    },
    "Apple__healthy": {
        symptoms: "No visible symptoms.",
        precautions: "Maintain proper plant care and monitor for pests.",
        cure: "Continue regular maintenance."
    },
    "Coffee__healthy": {
        symptoms: "Healthy leaves, stems, and fruit.",
        precautions: "Regularly prune and monitor for pests.",
        cure: "Continue proper care."
    },
    "Coffee__red_spider_mite": {
        symptoms: "Tiny red or green dots on leaves, causing leaf discoloration.",
        precautions: "Maintain humidity and use miticides.",
        cure: "Use chemical or organic miticides like neem oil."
    },
    "Coffee__Rust": {
        symptoms: "Orange or yellow spots on leaves.",
        precautions: "Improve air circulation, avoid overhead watering.",
        cure: "Use fungicides like triazole-based fungicides."
    },
    "Corn(maize)__Cercospora_leaf_spot Gray_leaf_spot": {
        symptoms: "Grayish lesions on the leaves.",
        precautions: "Use resistant varieties, avoid working with wet plants.",
        cure: "Apply fungicides like tebuconazole."
    },
    "Corn(maize)__Common_rust_": {
        symptoms: "Rust-colored pustules on leaves.",
        precautions: "Rotate crops, remove infected plant debris.",
        cure: "Use fungicides containing chlorothalonil."
    },
    "Corn(maize)__healthy": {
        symptoms: "Healthy leaves and stalks.",
        precautions: "Maintain good soil fertility and care.",
        cure: "Regular maintenance and pest control."
    },
    "Corn(maize)__Northern_Leaf_Blight": {
        symptoms: "Long, narrow lesions with a light center on leaves.",
        precautions: "Space plants properly for good air circulation.",
        cure: "Use fungicides like propiconazole."
    },
    "Grape__Black_rot": {
        symptoms: "Black lesions on fruit and leaves.",
        precautions: "Remove affected fruit and leaves, and improve air circulation.",
        cure: "Use fungicides like thiophanate-methyl."
    },
    "Grape__Esca_(Black_Measles)": {
        symptoms: "White powdery spots on leaves and stems.",
        precautions: "Ensure proper air circulation, avoid overhead watering.",
        cure: "Use sulfur or fungicides like neem oil."
    },
    "Grape__healthy": {
        symptoms: "Healthy vines and fruit.",
        precautions: "Prune regularly and monitor for pests.",
        cure: "Continue with regular care."
    },
    "Grape__Leaf_blight_(Isariopsis_Leaf_Spot)": {
        symptoms: "Brown, irregular lesions on leaves.",
        precautions: "Prune affected leaves and improve air circulation.",
        cure: "Use fungicides like copper-based fungicides."
    },
    "Potato__Early_blight": {
        symptoms: "Concentric, dark lesions on leaves and stems.",
        precautions: "Remove affected plant parts and improve air circulation.",
        cure: "Use fungicides like chlorothalonil or mancozeb."
    },
    "Potato__healthy": {
        symptoms: "Healthy leaves and tubers.",
        precautions: "Ensure proper soil conditions and pest management.",
        cure: "Continue with regular care."
    },
    "Potato__Late_blight": {
        symptoms: "Dark, irregular spots on leaves with white mold on the underside.",
        precautions: "Avoid working with plants when wet, and remove infected parts.",
        cure: "Use fungicides like mefenoxam or copper-based fungicides."
    },
    "Strawberry__healthy": {
        symptoms: "Healthy fruit and leaves.",
        precautions: "Maintain good air circulation and proper watering.",
        cure: "Continue regular care."
    },
    "Strawberry__Leaf_scorch": {
        symptoms: "Yellowish or reddish edges on leaves.",
        precautions: "Avoid water stress and improve soil fertility.",
        cure: "Use fungicides like sulfur or copper-based products."
    },
    "Tomato__healthy": {
        symptoms: "Healthy leaves, stems, and fruit.",
        precautions: "Ensure proper spacing and regular maintenance.",
        cure: "Continue proper care."
    },
    "Tomato__Late_blight": {
        symptoms: "Dark, water-soaked lesions on leaves with a pale yellow halo.",
        precautions: "Remove affected plants and use resistant varieties.",
        cure: "Use fungicides like chlorothalonil or copper-based fungicides."
    },
    "Tomato_Septoria_leaf_spot": {
        symptoms: "Orange or yellowish spots on leaves.",
        precautions: "Plant resistant varieties, avoid wet leaves.",
        cure: "Apply fungicides containing chlorothalonil."
    },
    "Tomato__Tomato_Yellow_Leaf_Curl_Virus": {
        symptoms: "Yellowing of leaves, stunted growth, and curled leaves.",
        precautions: "Control whiteflies and remove infected plants.",
        cure: "No cure, but virus-free seeds and resistant varieties help."
    }
};

function getDiseaseDetails(disease) {
   return diseaseDatabase[disease] || null;
}
