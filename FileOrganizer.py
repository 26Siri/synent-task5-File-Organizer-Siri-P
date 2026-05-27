import os
import shutil

path = input("Enter folder path: ")

file_types = {
    "Images": [".jpg", ".jpeg", ".png", ".gif"],
    "Docs": [".pdf", ".docx", ".txt", ".pptx"],
    "Videos": [".mp4", ".mkv", ".avi"]
}

if not os.path.exists(path):
    print("Folder does not exist!")
    exit()

files = os.listdir(path)

for file in files:
    file_path = os.path.join(path, file)

    if os.path.isdir(file_path):
        continue

    ext = os.path.splitext(file)[1].lower()

    moved = False

    for folder, extensions in file_types.items():
        if ext in extensions:

            folder_path = os.path.join(path, folder)
            os.makedirs(folder_path, exist_ok=True)

            shutil.move(file_path, os.path.join(folder_path, file))

            print(f"Moved: {file} -> {folder}")
            moved = True
            break

    if not moved:
        other_path = os.path.join(path, "Others")
        os.makedirs(other_path, exist_ok=True)
        shutil.move(file_path, os.path.join(other_path, file))
        print(f"Moved: {file} -> Others")

print("\nFiles organized successfully!")