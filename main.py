from checks import DiskSpaceCheck, FolderSizeCheck, LargeFileCheck, WebsiteCheck
from config import load_config
import os
import json
from datetime import datetime
import argparse
import csv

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
def save_uptime_results(results):

    csv_file = os.path.join(
        os.path.dirname(__file__),
        "uptime.csv"
    )

    fieldnames = [
        "timestamp",
        "url",
        "status_code",
        "response_ms",
        "status"
    ]

    # Check whether the CSV file already exists
    file_exists = os.path.exists(csv_file)

    with open(csv_file, "a", newline="") as file:

        writer = csv.DictWriter(
            file,
            fieldnames=fieldnames
        )

        # Write headings only for a new file
        if not file_exists:
            writer.writeheader()

        timestamp = datetime.now().strftime(
            "%Y-%m-%d %H:%M:%S"
        )

        # Save only website monitoring results
        for result in results:

            if "url" in result:

                writer.writerow({
                    "timestamp": timestamp,
                    "url": result["url"],
                    "status_code": result["status_code"],
                    "response_ms": result["response_ms"],
                    "status": result["status"]
                })

    print("Website monitoring results saved to uptime.csv")
def print_uptime_report():

    csv_file = os.path.join(
        os.path.dirname(__file__),
        "uptime.csv"
    )

    if not os.path.exists(csv_file):
        print("No website monitoring history found.")
        return

    website_data = {}

    with open(csv_file, "r", newline="") as file:

        reader = csv.DictReader(file)

        for row in reader:

            url = row["url"]

            if url not in website_data:
                website_data[url] = {
                    "total": 0,
                    "up": 0,
                    "response_times": []
                }

            website_data[url]["total"] += 1

            status_code = row["status_code"]

            if status_code:
                status_code = int(status_code)

                if 200 <= status_code < 300:
                    website_data[url]["up"] += 1

            response_time = row["response_ms"]

            if response_time:
                website_data[url]["response_times"].append(
                    float(response_time)
                )

    print("\n==========================================")
    print("          PySentinel Uptime Report")
    print("==========================================")

    for url, data in website_data.items():

        total = data["total"]
        up = data["up"]

        uptime = (up / total) * 100

        response_times = data["response_times"]

        if response_times:
            average = sum(response_times) / len(response_times)
            average_text = f"{average:.2f} ms"
        else:
            average_text = "N/A"

        print(f"\nWebsite: {url}")
        print(f"Uptime: {uptime:.2f}%")
        print(f"Average Response Time: {average_text}")
        print(f"Total Checks: {total}")

    print("\n==========================================")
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

    parser.add_argument(
        "--uptime-report",
        action="store_true",
        help="Display website uptime report"
    )

    args = parser.parse_args()

    if args.summary:
        print_summary()
        return

    if args.uptime_report:
        print_uptime_report()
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
    save_uptime_results(results)

    print("===================================")


if __name__ == "__main__":
    main()