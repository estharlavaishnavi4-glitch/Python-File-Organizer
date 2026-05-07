import os
import shutil
from datetime import datetime

# File categories
FILE_TYPES = {
    "Images": [".jpg", ".jpeg", ".png"],
    "Documents": [".pdf", ".docx", ".txt"],
    "Videos": [".mp4", ".mkv"],
    "Music": [".mp3"]
}

# Log function
def write_log(message):
    with open("operation_log.txt", "a") as log:
        log.write(f"{datetime.now()} - {message}\n")

# User input
folder_path = input("Enter folder path to organize: ")

# Check folder exists
if not os.path.exists(folder_path):
    print("Folder does not exist!")
    write_log("ERROR: Folder does not exist")
else:
    try:
        files = os.listdir(folder_path)

        for file in files:
            file_path = os.path.join(folder_path, file)

            # Skip folders
            if os.path.isdir(file_path):
                continue

            extension = os.path.splitext(file)[1].lower()

            moved = False

            for folder_name, extensions in FILE_TYPES.items():

                if extension in extensions:

                    destination_folder = os.path.join(folder_path, folder_name)

                    # Create folder if not exists
                    if not os.path.exists(destination_folder):
                        os.makedirs(destination_folder)

                    # Move file
                    shutil.move(file_path,
                                os.path.join(destination_folder, file))

                    print(f"Moved: {file} → {folder_name}")

                    write_log(f"Moved {file} to {folder_name}")

                    moved = True
                    break

            if not moved:
                print(f"Skipped: {file}")
                write_log(f"Skipped {file}")

        print("\nFile organization completed successfully!")

    except Exception as e:
        print("An error occurred:", e)
        write_log(f"ERROR: {str(e)}")
