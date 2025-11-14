import os
import torch
import torch.nn as nn
import torch.optim as optim
from torchvision import datasets, models, transforms
from torch.utils.data import DataLoader, WeightedRandomSampler
from PIL import Image
from tqdm import tqdm
import numpy as np
import matplotlib.pyplot as plt
from sklearn.metrics import confusion_matrix, ConfusionMatrixDisplay

# Set device
device = torch.device("cuda" if torch.cuda.is_available() else "cpu")
print(f"Using device: {device}")

# Paths to dataset folders
dataset_config = {
    "model1": {"base_dir": "dataset", "batch_size": 32, "num_epochs": 10, "trained_model_path": r"C:\Users\VICTUS\Downloads\APP\trained_model1.pth"},
    "model2": {"base_dir": "Data", "batch_size": 32, "num_epochs": 10, "trained_model_path": r"C:\Users\VICTUS\Downloads\APP\APP2\trained.pth"}
}


# Hyperparameters
learning_rate = 0.001

# Data transforms
data_transforms = {
    "train": transforms.Compose([
        transforms.RandomResizedCrop(224),
        transforms.RandomHorizontalFlip(),
        transforms.RandomRotation(20),
        transforms.ColorJitter(brightness=0.2, contrast=0.2, saturation=0.2, hue=0.2),
        transforms.ToTensor(),
        transforms.Normalize(mean=[0.485, 0.456, 0.406], std=[0.229, 0.224, 0.225])
    ]),
    "validate": transforms.Compose([
        transforms.Resize((224, 224)),
        transforms.ToTensor(),
        transforms.Normalize(mean=[0.485, 0.456, 0.406], std=[0.229, 0.224, 0.225])
    ]),
    "test": transforms.Compose([
        transforms.Resize((224, 224)),
        transforms.ToTensor(),
        transforms.Normalize(mean=[0.485, 0.456, 0.406], std=[0.229, 0.224, 0.225])
    ])
}

def load_data(config):
    base_dir = config["base_dir"]
    train_dir = os.path.join(base_dir, "train" if "train" in os.listdir(base_dir) else "Train")
    val_dir = os.path.join(base_dir, "validate" if "validate" in os.listdir(base_dir) else "Validate")
    test_dir = os.path.join(base_dir, "test" if "test" in os.listdir(base_dir) else "Test")

    datasets_dict = {
        "train": datasets.ImageFolder(train_dir, transform=data_transforms["train"]),
        "validate": datasets.ImageFolder(val_dir, transform=data_transforms["validate"]),
        "test": datasets.ImageFolder(test_dir, transform=data_transforms["test"])
    }

    dataloaders = {
        "train": DataLoader(datasets_dict["train"], batch_size=config["batch_size"], shuffle=True),
        "validate": DataLoader(datasets_dict["validate"], batch_size=config["batch_size"], shuffle=False),
        "test": DataLoader(datasets_dict["test"], batch_size=config["batch_size"], shuffle=False)
    }
    
    num_classes = len(os.listdir(train_dir))
    return dataloaders, num_classes, datasets_dict["train"].classes

# Model setup
def build_model(num_classes):
    model = models.resnet50(pretrained=True)
    model.fc = nn.Linear(model.fc.in_features, num_classes)
    return model.to(device)

# Function to load the trained model
def load_trained_model(model, model_path):
    model.load_state_dict(torch.load(model_path))
    model.eval()
    return model

# Test the model
def test_model(model, dataloader):
    correct = 0
    total = 0
    with torch.no_grad():
        for inputs, labels in dataloader:
            inputs, labels = inputs.to(device), labels.to(device)
            outputs = model(inputs)
            _, preds = torch.max(outputs, 1)
            correct += (preds == labels).sum().item()
            total += labels.size(0)
    print(f"Test Accuracy: {correct / total:.4f}")

# Predict image function
def predict_image(model, image_path, class_names):
    transform = data_transforms["test"]
    image = Image.open(image_path).convert("RGB")
    input_tensor = transform(image).unsqueeze(0).to(device)

    with torch.no_grad():
        outputs = model(input_tensor)
        _, predicted_class = torch.max(outputs, 1)

    return class_names[predicted_class.item()]

# Main driver
def main():
    model_key = "model1"  # or "model2" for the second dataset
    config = dataset_config[model_key]
    dataloaders, num_classes, class_names = load_data(config)
    
    # Build and load the trained model
    model = build_model(num_classes)
    model = load_trained_model(model, config["trained_model_path"])

    # Test the model
    test_model(model, dataloaders["test"])

    # Predict a sample image
    image_path = "Rust.jpg"  # Replace with your test image path
    prediction = predict_image(model, image_path, class_names)
    print(f"Predicted: {prediction}")

if __name__ == "__main__":
    main()
