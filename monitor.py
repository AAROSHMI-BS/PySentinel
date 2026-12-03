import shutil
import os


def disk_usage(path):
    total, used, free = shutil.disk_usage(path)

    total_gb = total / (1024 ** 3)
    used_gb = used / (1024 ** 3)
    free_gb = free / (1024 ** 3)

    return total_gb, used_gb, free_gb
def human_size(num_bytes):

    if num_bytes < 1024:
        return f"{num_bytes} B"

    elif num_bytes < 1024 ** 2:
        return f"{num_bytes / 1024:.1f} KB"

    elif num_bytes < 1024 ** 3:
        return f"{num_bytes / (1024 ** 2):.1f} MB"

    else:
        return f"{num_bytes / (1024 ** 3):.1f} GB"


# Testing
result = disk_usage("D:\\")

print("Total Storage:", round(result[0], 2), "GB")
print("Used Storage:", round(result[1], 2), "GB")
print("Free Storage:", round(result[2], 2), "GB")
print("\n--- Human Size Testing ---")

print(human_size(500))
print(human_size(2048))
print(human_size(5242880))
print(human_size(2147483648))
def folder_size(path):

    total_size = 0

    for root, dirs, files in os.walk(path):

        for file in files:

            file_path = os.path.join(root, file)

            try:
                total_size += os.path.getsize(file_path)

            except OSError:
                continue

    return total_size
downloads_path = os.path.expanduser("~/Downloads")

size = folder_size(downloads_path)

print("\n--- Folder Size Testing ---")
print("Downloads Folder Size:", human_size(size))
def largest_files(path, n):

    file_list = []

    for root, dirs, files in os.walk(path):

        for file in files:

            file_path = os.path.join(root, file)

            try:
                file_size = os.path.getsize(file_path)

                file_list.append((file_size, file_path))

            except OSError:
                continue

    file_list.sort(reverse=True)

    return file_list[:n]
print("\n--- Largest Files Testing ---")

top_files = largest_files(downloads_path, 5)

for size, filepath in top_files:

    print(human_size(size), "-", filepath)