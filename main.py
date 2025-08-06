import os
import shutil

folder_path = input("Enter the folder path:\n ")

for item in os.listdir(folder_path):
    full_path = os.path.join(folder_path, item)

    if os.path.isfile(full_path):
        _, file_extension = os.path.splitext(item)
        if file_extension:
            ext_folder = file_extension[1:]
            ext_folder_path = os.path.join(folder_path, ext_folder)
            os.makedirs(ext_folder_path, exist_ok=True )
            destination_path = os.path.join(ext_folder_path, item)
            shutil.move(full_path, destination_path)
        else:
            pass
    else:
        pass
