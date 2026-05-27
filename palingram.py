import os
import shutil

# Dictionary that maps file extensions to folder names
FILE_FORMATS = {
    'Images': ['.jpg', '.jpeg', '.png', '.gif', '.bmp', '.tiff'],
    'Documents': ['.pdf', '.docx', '.doc', '.txt', '.pptx', '.xlsx'],
    'Videos': ['.mp4', '.mov', '.avi', '.mkv'],
    'Music': ['.mp3', '.wav', '.aac', '.flac'],
    'Archives': ['.zip', '.rar', '.tar', '.gz'],
    'Scripts': ['.py', '.js', '.html', '.css'],
    'Others': []
}

# Function to create folders if they don't exist
def create_folder(path):
    if not os.path.exists(path):
        os.makedirs(path)

# Function to organize files in the target directory
def organize_files(directory_path):
    # Get a list of all files in the directory
    files = [file for file in os.listdir(directory_path) if os.path.isfile(os.path.join(directory_path, file))]

    for file in files:
        file_path = os.path.join(directory_path, file)
        # Extract file extension
        file_ext=os.path.splitext(file)[1].lower()
        
        moved = False
        for folder, extensions in FILE_FORMATS.items():
            # If the file extension matches one of the categories
            if file_ext in extensions:
                folder_path = os.path.join(directory_path, folder)
                create_folder(folder_path)
                shutil.move(file_path, folder_path)
                print(f'Moved {file} to {folder}')
                moved = True
                break

        # If no matching extension, move to "Others"
        if not moved:
            others_folder = os.path.join(directory_path, 'Others')
            create_folder(others_folder)
            shutil.move(file_path, others_folder)
            print(f'Moved {file} to Others')

if __name__ == "__main__":
    # Provide the directory you want to organize
    target_directory = input("Enter the directory path to organize: ").strip()
    print(target_directory)
    
    if os.path.exists(target_directory):
        organize_files(target_directory)
        print("File organization complete!")
    else:
        print("The specified directory does not exist.")
