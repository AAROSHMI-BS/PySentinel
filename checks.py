import os
import shutil


# Base class
class Check:
    def __init__(self, name):
        self.name = name

    def run(self):
        raise NotImplementedError(
            "Subclasses must implement the run() method"
        )


# Disk Space Check
class DiskSpaceCheck(Check):
    def __init__(self, path, min_free_percent, fail_free_percent):
        super().__init__("Disk Space Check")
        self.path = path
        self.min_free_percent = min_free_percent
        self.fail_free_percent = fail_free_percent

    def run(self):
        total, used, free = shutil.disk_usage(self.path)
        free_percent = (free / total) * 100

        if free_percent < self.fail_free_percent:
            status = "FAIL"
        elif free_percent < self.min_free_percent:
            status = "WARN"
        else:
            status = "OK"

        return {
            "name": self.name,
            "status": status,
            "detail": f"Free disk space: {free_percent:.2f}%"
        }


# Folder Size Check
class FolderSizeCheck(Check):
    def __init__(self, path, max_folder_mb, fail_folder_mb):
        super().__init__("Folder Size Check")
        self.path = path
        self.max_folder_mb = max_folder_mb
        self.fail_folder_mb = fail_folder_mb

    def run(self):
        total_size = 0

        for root, dirs, files in os.walk(self.path):
            for file in files:
                file_path = os.path.join(root, file)

                try:
                    total_size += os.path.getsize(file_path)
                except OSError:
                    continue

        folder_size_mb = total_size / (1024 ** 2)

        if folder_size_mb >= self.fail_folder_mb:
            status = "FAIL"
        elif folder_size_mb >= self.max_folder_mb:
            status = "WARN"
        else:
            status = "OK"

        return {
            "name": self.name,
            "status": status,
            "detail": f"Folder size: {folder_size_mb:.2f} MB"
        }
class LargeFileCheck(Check):
    def __init__(self, path, max_file_mb, fail_file_mb):
        super().__init__("Large File Check")

        self.path = path
        self.max_file_mb = max_file_mb
        self.fail_file_mb = fail_file_mb

    def run(self):
        largest_size = 0
        largest_path = None

        for root, dirs, files in os.walk(self.path):
            for file in files:
                file_path = os.path.join(root, file)

                try:
                    file_size = os.path.getsize(file_path)

                    if file_size > largest_size:
                        largest_size = file_size
                        largest_path = file_path

                except OSError:
                    continue

        largest_size_mb = largest_size / (1024 ** 2)

        if largest_size_mb >= self.fail_file_mb:
            status = "FAIL"

        elif largest_size_mb >= self.max_file_mb:
            status = "WARN"

        else:
            status = "OK"

        return {
            "name": self.name,
            "status": status,
            "detail": (
                f"Largest file: {largest_size_mb:.2f} MB "
                f"({largest_path})"
            )
        }


# Testing
if __name__ == "__main__":
    check = LargeFileCheck(
        path="D:\\PySentinel",
        max_file_mb=500,
        fail_file_mb=1000
    )

    result = check.run()
    print(result)