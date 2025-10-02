import os
import random
import shutil

def split_dataset(images_folder, labels_folder, output_folder, split_ratios=(0.7, 0.15, 0.15)):
    # Ensure the split ratios sum to 1
    assert sum(split_ratios) == 1, "Split ratios must sum to 1."
    
    # Get a list of all image filenames (without extensions)
    image_files = [f for f in os.listdir(images_folder) if f.lower().endswith(('.jpeg'))]
    image_names = [os.path.splitext(f)[0] for f in image_files]
    
    # Shuffle the filenames
    random.shuffle(image_names)
    
    # Calculate split sizes
    total_images = len(image_names)
    train_size = int(split_ratios[0] * total_images)
    val_size = int(split_ratios[1] * total_images)
    
    # Split the dataset
    train_images = image_names[:train_size]
    val_images = image_names[train_size:train_size + val_size]
    test_images = image_names[train_size + val_size:]
    
    # Prepare output directories
    for split in ['train', 'val', 'test']:
        os.makedirs(os.path.join(output_folder, 'images', split), exist_ok=True)
        os.makedirs(os.path.join(output_folder, 'labels', split), exist_ok=True)
    
    # Helper function to move files
    def move_files(image_list, split):
        for name in image_list:
            # Move image
            image_path = os.path.join(images_folder, name + ".jpg")  # Assuming .jpg for all images
            if not os.path.exists(image_path):  # Handle other extensions
                image_path = os.path.join(images_folder, name + ".jpeg")
                if not os.path.exists(image_path):
                    image_path = os.path.join(images_folder, name + ".png")
            
            if os.path.exists(image_path):
                shutil.copy(image_path, os.path.join(output_folder, 'images', split))
            else:
                print(f"Image file not found: {name}")

            # Move label
            label_path = os.path.join(labels_folder, name + ".txt")
            if os.path.exists(label_path):
                shutil.copy(label_path, os.path.join(output_folder, 'labels', split))
            else:
                print(f"Label file not found: {name}")

    # Move files for each split
    move_files(train_images, 'train')
    move_files(val_images, 'val')
    move_files(test_images, 'test')
    
    print("Dataset split completed.")
    print(f"Train: {len(train_images)}, Val: {len(val_images)}, Test: {len(test_images)}")

if __name__ == "__main__":
    images_folder = r"C:\Users\Andy\Documents\Year4\FQ\ECS174\Project\ECS174-Final-Project--Bee-Object-Detection-\data_fixed\images\images"
    labels_folder = r"C:\Users\Andy\Documents\Year4\FQ\ECS174\Project\ECS174-Final-Project--Bee-Object-Detection-\data_fixed\labels\labels"
    output_folder = r"C:\Users\Andy\Documents\Year4\FQ\ECS174\Project\ECS174-Final-Project--Bee-Object-Detection-\data_split_fixed"

    # Perform the split
    split_dataset(images_folder, labels_folder, output_folder)
