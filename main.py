from checks import DiskSpaceCheck, FolderSizeCheck, LargeFileCheck
from config import load_config


def main():
    # Load configuration
    config = load_config()

    # Get folders to monitor
    folders = config["folders_to_watch"]

    # Create monitoring checks
    checks = []

    for folder in folders:

        checks.append(
            DiskSpaceCheck(
                path=folder,
                min_free_percent=config["min_free_percent"],
                fail_free_percent=config["fail_free_percent"]
            )
        )

        checks.append(
            FolderSizeCheck(
                path=folder,
                max_folder_mb=config["max_folder_mb"],
                fail_folder_mb=config["fail_folder_mb"]
            )
        )

        checks.append(
            LargeFileCheck(
                path=folder,
                max_file_mb=config["max_file_mb"],
                fail_file_mb=config["fail_file_mb"]
            )
        )

    # Run all checks
    for check in checks:
        result = check.run()
        print(result)


if __name__ == "__main__":
    main()