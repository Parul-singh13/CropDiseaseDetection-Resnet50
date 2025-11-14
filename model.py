import os
import torch
import torch.nn as nn
import torch.optim as optim
from torchvision import datasets, models, transforms
from torch.utils.data import DataLoader, WeightedRandomSampler
from tqdm import tqdm
import numpy as np
import matplotlib.pyplot as plt
from sklearn.metrics import confusion_matrix, ConfusionMatrixDisplay

# Set device
device = torch.device("cuda" if torch.cuda.is_available() else "cpu")
print(f"Using device: {device}")

# Paths to dataset folders
base_dir = "dataset"  # Change this to your dataset's path
train_dir = os.path.join(base_dir, "train")
val_dir = os.path.join(base_dir, "validate")
test_dir = os.path.join(base_dir, "test")

# Hyperparameters
batch_size = 32
learning_rate = 0.001
num_epochs = 10
num_classes = len(os.listdir(train_dir))

# Data transforms
data_transforms = {
    "train": transforms.Compose([
        transforms.RandomResizedCrop(224),
        transforms.RandomHorizontalFlip(),
        transforms.RandomRotation(10),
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
    ]),
}

# Dataset and loaders
datasets_dict = {
    "train": datasets.ImageFolder(train_dir, transform=data_transforms["train"]),
    "validate": datasets.ImageFolder(val_dir, transform=data_transforms["validate"]),
    "test": datasets.ImageFolder(test_dir, transform=data_transforms["test"]),
}

class_counts = np.bincount([label for _, label in datasets_dict["train"]])
class_weights = torch.tensor(class_counts.sum() / (len(class_counts) * class_counts), dtype=torch.float).to(device)

train_sampler = WeightedRandomSampler(
    weights=[class_weights[label] for _, label in datasets_dict["train"]],
    num_samples=len(datasets_dict["train"]),
    replacement=True
)

dataloaders = {
    "train": DataLoader(datasets_dict["train"], batch_size=batch_size, sampler=train_sampler),
    "validate": DataLoader(datasets_dict["validate"], batch_size=batch_size, shuffle=False),
    "test": DataLoader(datasets_dict["test"], batch_size=batch_size, shuffle=False),
}

# Model setup
model = models.resnet50(pretrained=True)
model.fc = nn.Linear(model.fc.in_features, num_classes)
model = model.to(device)

criterion = nn.CrossEntropyLoss(weight=class_weights)
optimizer = optim.Adam(model.parameters(), lr=learning_rate)
scheduler = optim.lr_scheduler.StepLR(optimizer, step_size=5, gamma=0.1)

# Utility functions
def save_model(model, path):
    torch.save(model.state_dict(), path)
    print(f"Model saved to {path}")

def plot_training_progress(train_loss, val_loss, train_acc, val_acc):
    # Convert PyTorch tensors to floats if necessary
    train_acc = [acc.item() if isinstance(acc, torch.Tensor) else acc for acc in train_acc]
    val_acc = [acc.item() if isinstance(acc, torch.Tensor) else acc for acc in val_acc]
    
    epochs = range(1, len(train_loss) + 1)
    plt.figure(figsize=(12, 5))

    plt.subplot(1, 2, 1)
    plt.plot(epochs, train_loss, label="Train Loss")
    plt.plot(epochs, val_loss, label="Validation Loss")
    plt.legend()
    plt.title("Loss Over Epochs")

    plt.subplot(1, 2, 2)
    plt.plot(epochs, train_acc, label="Train Accuracy")
    plt.plot(epochs, val_acc, label="Validation Accuracy")
    plt.legend()
    plt.title("Accuracy Over Epochs")

    plt.show()
def plot_confusion_matrix(model, dataloader, class_names, device):
    model.eval()
    all_preds = []
    all_labels = []

    with torch.no_grad():
        for inputs, labels in dataloader:
            inputs, labels = inputs.to(device), labels.to(device)
            outputs = model(inputs)
            _, preds = torch.max(outputs, 1)
            all_preds.extend(preds.cpu().numpy())
            all_labels.extend(labels.cpu().numpy())

    cm = confusion_matrix(all_labels, all_preds)
    disp = ConfusionMatrixDisplay(confusion_matrix=cm, display_labels=class_names)
    disp.plot(cmap=plt.cm.Blues)
    plt.show()

# Training function
def train_model(model, dataloaders, criterion, optimizer, scheduler, num_epochs):
    train_loss, val_loss, train_acc, val_acc = [], [], [], []
    best_acc = 0.0

    for epoch in range(num_epochs):
        print(f"Epoch {epoch + 1}/{num_epochs}")
        print("-" * 10)

        for phase in ["train", "validate"]:
            if phase == "train":
                model.train()
            else:
                model.eval()

            running_loss = 0.0
            running_corrects = 0

            for inputs, labels in tqdm(dataloaders[phase]):
                inputs, labels = inputs.to(device), labels.to(device)
                optimizer.zero_grad()

                with torch.set_grad_enabled(phase == "train"):
                    outputs = model(inputs)
                    _, preds = torch.max(outputs, 1)
                    loss = criterion(outputs, labels)

                    if phase == "train":
                        loss.backward()
                        optimizer.step()

                running_loss += loss.item() * inputs.size(0)
                running_corrects += torch.sum(preds == labels.data)

            epoch_loss = running_loss / len(dataloaders[phase].dataset)
            epoch_acc = running_corrects.double() / len(dataloaders[phase].dataset)

            if phase == "train":
                train_loss.append(epoch_loss)
                train_acc.append(epoch_acc)
            else:
                val_loss.append(epoch_loss)
                val_acc.append(epoch_acc)

            print(f"{phase.capitalize()} Loss: {epoch_loss:.4f} Acc: {epoch_acc:.4f}")

            if phase == "validate" and epoch_acc > best_acc:
                best_acc = epoch_acc
                save_model(model, "trained_model1.pth")

        scheduler.step()

    plot_training_progress(train_loss, val_loss, train_acc, val_acc)
    print("Training complete.")
    print(f"Best Validation Accuracy: {best_acc:.4f}")

train_model(model, dataloaders, criterion, optimizer, scheduler, num_epochs)

# Test the model
plot_confusion_matrix(model, dataloaders["test"], datasets_dict["train"].classes, device)
