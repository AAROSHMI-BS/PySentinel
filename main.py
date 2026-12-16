from checks import DiskSpaceCheck, FolderSizeCheck, LargeFileCheck, WebsiteCheck
from config import load_config
import os
import json
from datetime import datetime
import argparse

os.system("")

GREEN = "\033[92m"
YELLOW = "\033[93m"
RED = "\033[91m"
RESET = "\033[0m"

def display_result(result):
    status = result["status"]

    if status == "OK":
        color = GREEN
    elif status == "WARN":
        color = YELLOW
    else:
        color = RED

    print(
        f"{color}[{status}] {result['name']}{RESET}"
    )
    print(f"       {result['detail']}")
    print()
def save_history(results):
    history_file = os.path.join(
        os.path.dirname(__file__),
        "history.json"
    )

    # Load existing history
    if os.path.exists(history_file):
        with open(history_file, "r") as file:
            history = json.load(file)
    else:
        history = []

    # Create a new run entry
    new_entry = {
        "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "results": results
    }

    # Add the new entry
    history.append(new_entry)

    # Keep only the latest 50 runs
    history = history[-50:]

    # Save updated history
    with open(history_file, "w") as file:
        json.dump(history, file, indent=4)

    print("Monitoring results saved to history.json")
def print_summary():
    history_file = os.path.join(
        os.path.dirname(__file__),
        "history.json"
    )

    if not os.path.exists(history_file):
        print("No monitoring history found.")
        return

    with open(history_file, "r") as file:
        history = json.load(file)

    if not history:
        print("No monitoring history available.")
        return

    failure_counts = {}

    for entry in history:
        for result in entry["results"]:

            check_name = result["name"]

            if check_name not in failure_counts:
                failure_counts[check_name] = 0

            if result["status"] == "FAIL":
                failure_counts[check_name] += 1

    print("\n====================================")
    print("       PySentinel Failure Summary")
    print("====================================")

    print(f"\nTotal monitoring runs: {len(history)}\n")

    for name, count in failure_counts.items():
        print(f"{name}: {count} failures")

    print("\n====================================")

def main():
    parser = argparse.ArgumentParser(
        description="PySentinel System Monitor"
    )

    parser.add_argument(
        "--summary",
        action="store_true",
        help="Display monitoring failure summary"
    )

    args = parser.parse_args()

    if args.summary:
        print_summary()
        return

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
        # Create website monitoring checks
        for site in config["sites"]:
            checks.append(
                WebsiteCheck(
                    url=site,
                    slow_response_ms=config["slow_response_ms"]
                )
            )

    # Run all checks
    print("\n===================================")
    print("       PySentinel System Monitor")
    print("===================================\n")

    results = []

    for check in checks:
        result = check.run()
        results.append(result)
        display_result(result)

    save_history(results)
    print("===================================")


if __name__ == "__main__":
    main()