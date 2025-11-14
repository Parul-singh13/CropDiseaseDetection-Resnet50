import torch
import torchvision.transforms as transforms
from torchvision import models
from PIL import Image
import os

# Set device
device = torch.device("cuda" if torch.cuda.is_available() else "cpu")

# Load class names
base_dir = "dataset"
train_dir = os.path.join(base_dir, "train")
class_names = os.listdir(train_dir)

# Load the trained model
model = models.resnet50(pretrained=True)
model.fc = torch.nn.Linear(model.fc.in_features, len(class_names))
model.load_state_dict(torch.load("trained_model.pth"))
model = model.to(device)
model.eval()

# Define transformation for the input image
transform = transforms.Compose([
    transforms.Resize((224, 224)),
    transforms.ToTensor(),
    transforms.Normalize(mean=[0.485, 0.456, 0.406], std=[0.229, 0.224, 0.225])
])

# Prediction function
def predict_image(image_path):
    image = Image.open(image_path).convert("RGB")
    input_tensor = transform(image).unsqueeze(0).to(device)

    with torch.no_grad():
        outputs = model(input_tensor)
        _, predicted_class = torch.max(outputs, 1)

    return class_names[predicted_class.item()]

# Test the prediction
if __name__ == "__main__":
    image_path = "Photo.JPG"
    if not os.path.exists(image_path):
        print(f"Image not found: {image_path}")
    else:
        prediction = predict_image(image_path)
        print(f"The predicted disease is: {prediction}")
