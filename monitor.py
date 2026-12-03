import shutil
import os
from datetime import datetime


# 1. Check disk usage
def disk_usage(path):
    total, used, free = shutil.disk_usage(path)

    total_gb = total / (1024 ** 3)
    used_gb = used / (1024 ** 3)
    free_gb = free / (1024 ** 3)

    return total_gb, used_gb, free_gb


# 2. Convert bytes into readable format
def human_size(num_bytes):

    if num_bytes < 1024:
        return f"{num_bytes} B"

    elif num_bytes < 1024 ** 2:
        return f"{num_bytes / 1024:.1f} KB"

    elif num_bytes < 1024 ** 3:
        return f"{num_bytes / (1024 ** 2):.1f} MB"

    else:
        return f"{num_bytes / (1024 ** 3):.1f} GB"


# 3. Calculate total folder size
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


# 4. Find the largest files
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
# 5. Main program
def main():

    # Ask the user for a folder path
    path = input("Enter folder path (Press Enter for current folder): ")

    # Use current folder if input is empty
    if path == "":
        path = os.getcwd()

    # Check whether the folder exists
    if not os.path.exists(path) or not os.path.isdir(path):
        print("Error: The specified folder does not exist.")
        return

    # Get current date and time
    current_time = datetime.now()

    print("\n========== SYSTEM HEALTH REPORT ==========")
    print("Date and Time:", current_time.strftime("%Y-%m-%d %H:%M:%S"))
    # Get disk usage information
    total, used, free = disk_usage(path)

    print("\n--- DISK USAGE ---")
    print("Total Storage:", round(total, 2), "GB")
    print("Used Storage:", round(used, 2), "GB")
    print("Free Storage:", round(free, 2), "GB")
    # Calculate folder size
    total_folder_size = folder_size(path)

    print("\n--- FOLDER INFORMATION ---")
    print("Folder Path:", path)
    print("Total Folder Size:", human_size(total_folder_size))
    # Find the five largest files
    top_files = largest_files(path, 5)

    print("\n--- TOP 5 LARGEST FILES ---")

    if top_files:
        for size, filepath in top_files:
            print(human_size(size), "-", filepath)
    else:
        print("No files found.")
    # Save report summary to log file
    log_entry = (
        f"{current_time.strftime('%Y-%m-%d %H:%M:%S')} | "
        f"Folder: {path} | "
        f"Total: {total:.2f} GB | "
        f"Used: {used:.2f} GB | "
        f"Free: {free:.2f} GB | "
        f"Folder Size: {human_size(total_folder_size)}\n"
    )

    with open("health_log.txt", "a") as log_file:
        log_file.write(log_entry)

    print("\nReport saved successfully to health_log.txt")
if __name__ == "__main__":
    main()