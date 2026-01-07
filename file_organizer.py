import os
import shutil


class FileOrganizer:
    def __init__(self, directory_path):
        self.directory_path = directory_path

        self.file_types = {
            "Images": [".jpg", ".jpeg", ".png", ".gif"],
            "Documents": [".pdf", ".docx", ".doc", ".txt", ".pptx", ".xlsx"],
            "Videos": [".mp4", ".avi", ".mkv"]
        }

    def organize(self):
        if not os.path.exists(self.directory_path):
            print("Directory does not exist.")
            return

        for folder in ["Images", "Documents", "Videos", "Others"]:
            folder_path = os.path.join(self.directory_path, folder)
            os.makedirs(folder_path, exist_ok=True)

        for file_name in os.listdir(self.directory_path):
            file_path = os.path.join(self.directory_path, file_name)

            if os.path.isdir(file_path):
                continue

            moved = False
            _, extension = os.path.splitext(file_name.lower())

            for folder, extensions in self.file_types.items():
                if extension in extensions:
                    shutil.move(
                        file_path,
                        os.path.join(self.directory_path, folder, file_name)
                    )
                    moved = True
                    break

            if not moved:
                shutil.move(
                    file_path,
                    os.path.join(self.directory_path, "Others", file_name)
                )

        print("Files organized successfully.")
