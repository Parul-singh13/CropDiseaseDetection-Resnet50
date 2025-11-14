import os
import shutil
from random import shuffle

def correct_dataset_split(base_dir, train_ratio=0.7, val_ratio=0.15, test_ratio=0.15):
    # Ensure ratios sum to 1
    if train_ratio + val_ratio + test_ratio != 1.0:
        raise ValueError("Train, validation, and test ratios must sum to 1.0")

    # Define paths for train, validate, and test folders
    train_dir = os.path.join(base_dir, 'train')
    val_dir = os.path.join(base_dir, 'validate')
    test_dir = os.path.join(base_dir, 'test')

    # Temporary directory for redistribution
    temp_dir = os.path.join(base_dir, 'temp')
    os.makedirs(temp_dir, exist_ok=True)

    # Adjust dataset class by class
    for class_name in os.listdir(train_dir):
        print(f"Processing class: {class_name}")
        
        # Get all files for the class
        train_files = [os.path.join(train_dir, class_name, f) for f in os.listdir(os.path.join(train_dir, class_name))]
        val_files = [os.path.join(val_dir, class_name, f) for f in os.listdir(os.path.join(val_dir, class_name))]
        test_files = [os.path.join(test_dir, class_name, f) for f in os.listdir(os.path.join(test_dir, class_name))]
        
        all_files = train_files + val_files + test_files
        shuffle(all_files)  # Shuffle to ensure random redistribution

        # Calculate target sizes
        total_files = len(all_files)
        train_target = int(total_files * train_ratio)
        val_target = int(total_files * val_ratio)
        test_target = total_files - train_target - val_target

        # Redistribute files
        for i, file in enumerate(all_files):
            if i < train_target:
                dest_dir = os.path.join(train_dir, class_name)
            elif i < train_target + val_target:
                dest_dir = os.path.join(val_dir, class_name)
            else:
                dest_dir = os.path.join(test_dir, class_name)
            
            os.makedirs(dest_dir, exist_ok=True)
            shutil.move(file, os.path.join(dest_dir, os.path.basename(file)))

    # Remove temporary directory
    shutil.rmtree(temp_dir)
    print("Dataset split corrected!")

# Example Usage
base_dir = 'dataset'  # Path to the parent folder containing train, validate, and test
correct_dataset_split(base_dir, train_ratio=0.7, val_ratio=0.15, test_ratio=0.15)
