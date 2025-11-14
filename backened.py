from flask import Flask, request, jsonify
import os
import torch
from torchvision import transforms, models
from PIL import Image
import torch.nn as nn
from flask_cors import CORS  # Import CORS

# Initialize Flask app
app = Flask(__name__)
CORS(app)  # Allow cross-origin requests

# Define device
device = torch.device("cuda" if torch.cuda.is_available() else "cpu")

# Model configurations
dataset_config = {
    "model1": {
        "trained_model_path": r"C:\\Users\\VICTUS\\Downloads\\APP\\trained_model1.pth",
        "base_dir": "dataset",
        "class_names": ['Apple__Apple_scab', 'Apple__Black_rot', 'Apple__Cedar_apple_rust', 'Apple__healthy',
                        'Coffee__healthy', 'Coffee__red_spider_mite', 'Coffee__Rust',
                        'Corn(maize)__Cercospora_leaf_spot Gray_leaf_spot', 'Corn(maize)__Common_rust_',
                        'Corn(maize)__healthy', 'Corn(maize)__Northern_Leaf_Blight', 'Grape__Black_rot',
                        'Grape__Esca_(Black_Measles)', 'Grape__healthy', 'Grape__Leaf_blight_(Isariopsis_Leaf_Spot)',
                        'Potato__Early_blight', 'Potato__healthy', 'Potato__Late_blight', 'Strawberry__healthy',
                        'Strawberry__Leaf_scorch', 'Tomato__healthy', 'Tomato__Late_blight',
                        'Tomato_Septoria_leaf_spot', 'Tomato__Tomato_Yellow_Leaf_Curl_Virus']
    },
    "model2": {
        "trained_model_path": r"C:\\Users\\VICTUS\\Downloads\\APP\\APP2\\trained.pth",
        "base_dir": "Data",
        "class_names": ['Healthy', 'Powdery', 'Rust']
    }
}

# Data transforms
data_transforms = {
    "test": transforms.Compose([
        transforms.Resize((224, 224)),
        transforms.ToTensor(),
        transforms.Normalize(mean=[0.485, 0.456, 0.406], std=[0.229, 0.224, 0.225])
    ])
}

# Load models
def load_model(config):
    # Use ResNet-50 as the base model
    model = models.resnet50(pretrained=True)
    num_classes = len(config["class_names"])
    model.fc = nn.Linear(model.fc.in_features, num_classes)

    # Load the trained model weights
    model.load_state_dict(torch.load(config["trained_model_path"], map_location=device))
    model = model.to(device)
    model.eval()
    return model

models = {
    "model1": load_model(dataset_config["model1"]),
    "model2": load_model(dataset_config["model2"])
}

@app.route('/predict', methods=['POST'])
def predict():
    # Check if a file is uploaded
    if 'file' not in request.files:
        return jsonify({'error': 'No file uploaded'}), 400

    # Check if the model is specified
    if 'model' not in request.form:
        return jsonify({'error': 'No model specified'}), 400

    file = request.files['file']
    selected_model = request.form['model']

    # Verify that the selected model exists
    if selected_model not in models:
        return jsonify({'error': f"Model '{selected_model}' not found"}), 400

    # Load the model and class names
    model = models[selected_model]
    class_names = dataset_config[selected_model]["class_names"]

    # Preprocess the image
    try:
        image = Image.open(file.stream).convert('RGB')
        input_tensor = data_transforms["test"](image).unsqueeze(0).to(device)
    except Exception as e:
        return jsonify({'error': f"Failed to preprocess image: {str(e)}"}), 500

    # Perform prediction
    try:
        with torch.no_grad():
            output = model(input_tensor)
            _, predicted_class = torch.max(output, 1)
            prediction = class_names[predicted_class.item()]
    except Exception as e:
        return jsonify({'error': f"Prediction failed: {str(e)}"}), 500

    return jsonify({'model': selected_model, 'prediction': prediction})

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)  # Make sure this matches the frontend port
