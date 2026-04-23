import os
import logging

def rename_files(folder_path, prefix):
    try:
        files = os.listdir(folder_path)
        for index, file in enumerate(files):
            old_path = os.path.join(folder_path, file)
            new_name = f"{prefix}_{index+1}{os.path.splitext(file)[1]}"
            new_path = os.path.join(folder_path, new_name)
            os.rename(old_path, new_path)
            logging.info(f"Renamed: {file} -> {new_name}")
        print("Files renamed successfully.")
    except Exception as e:
        logging.error(f"Error in renaming files: {e}")
        print("Error occurred while renaming files.")

def sort_files(folder_path):
    try:
        files = os.listdir(folder_path)
        for file in files:
            file_path = os.path.join(folder_path, file)
            if os.path.isfile(file_path):
                ext = file.split('.')[-1]
                new_folder = os.path.join(folder_path, ext)
                if not os.path.exists(new_folder):
                    os.makedirs(new_folder)
                new_path = os.path.join(new_folder, file)
                os.rename(file_path, new_path)
                logging.info(f"Moved: {file} -> {ext}/")
        print("Files sorted successfully.")
    except Exception as e:
        logging.error(f"Error in sorting files: {e}")
        print("Error occurred while sorting files.")

def clean_empty_files(folder_path):
    try:
        files = os.listdir(folder_path)
        for file in files:
            file_path = os.path.join(folder_path, file)
            if os.path.isfile(file_path) and os.path.getsize(file_path) == 0:
                os.remove(file_path)
                logging.info(f"Deleted empty file: {file}")
        print("Empty files removed successfully.")
    except Exception as e:
        logging.error(f"Error in cleaning files: {e}")
        print("Error occurred while cleaning files.")