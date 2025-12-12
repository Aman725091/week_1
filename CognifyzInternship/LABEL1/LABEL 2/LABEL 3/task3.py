import os
import shutil

def organize_files_by_extension(folder_path):
    if not os.path.isdir(folder_path):
        print(f"The folder path '{folder_path}' does not exist.")
        return
    
    # Create a dictionary to track folders created for each extension
    created_folders = {}

    for filename in os.listdir(folder_path):
        filepath = os.path.join(folder_path, filename)

        # Skip if it's a directory
        if os.path.isdir(filepath):
            continue

        # Get file extension, lowercased without dot
        ext = os.path.splitext(filename)[1].lower().strip('.')

        if not ext:  # Files without extension
            ext = 'no_extension'

        # Create folder for this extension if it doesn't exist
        if ext not in created_folders:
            folder_for_ext = os.path.join(folder_path, ext)
            os.makedirs(folder_for_ext, exist_ok=True)
            created_folders[ext] = folder_for_ext

        # Move file to the corresponding folder
        shutil.move(filepath, os.path.join(created_folders[ext], filename))
        print(f"Moved '{filename}' to folder '{ext}/'")

    print("File organization complete.")

# Example usage:
folder_to_organize = input("Enter the folder path to organize files: ")
organize_files_by_extension(folder_to_organize)
