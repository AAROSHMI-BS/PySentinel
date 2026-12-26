from checks import DiskSpaceCheck, FolderSizeCheck, LargeFileCheck, WebsiteCheck
from config import load_config
import os
import json
from datetime import datetime
import argparse
import csv
import time
import webbrowser
import html
from pathlib import Path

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
def calculate_uptime_statistics(rows):

    website_data = {}

    for row in rows:

        url = row["url"]

        if url not in website_data:
            website_data[url] = {
                "total": 0,
                "up": 0,
                "response_times": []
            }

        website_data[url]["total"] += 1

        status_code = row["status_code"]

        if status_code and 200 <= int(status_code) < 300:
            website_data[url]["up"] += 1

        response_ms = row["response_ms"]

        if response_ms:
            website_data[url]["response_times"].append(
                float(response_ms)
            )

    summary = {}

    for url, data in website_data.items():

        uptime = (
            data["up"] / data["total"]
        ) * 100

        response_times = data["response_times"]

        average_response = (
            sum(response_times) / len(response_times)
            if response_times else None
        )

        summary[url] = {
            "uptime_percent": uptime,
            "average_response_ms": average_response,
            "total_checks": data["total"]
        }

    return summary
def print_uptime_report():

    csv_file = os.path.join(
        os.path.dirname(__file__),
        "uptime.csv"
    )

    if not os.path.exists(csv_file):
        print("No website monitoring history found.")
        return

    with open(csv_file, "r", newline="") as file:
        reader = csv.DictReader(file)
        summary = calculate_uptime_statistics(reader)

    print("\n==========================================")
    print("          PySentinel Uptime Report")
    print("==========================================")

    for url, data in summary.items():

        uptime = data["uptime_percent"]
        average = data["average_response_ms"]
        total = data["total_checks"]

        average_text = (
            f"{average:.2f} ms"
            if average is not None
            else "N/A"
        )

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
def create_checks(config):

    checks = []

    # Create system monitoring checks
    for folder in config["folders_to_watch"]:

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

    return checks
def generate_status_page(results, refresh_seconds=10):

    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    rows = ""

    for result in results:

        name = html.escape(str(result.get("name", "Unknown")))
        detail = html.escape(str(result.get("detail", result.get("url", ""))))
        status = str(result.get("status", "UNKNOWN")).upper()

        status_class = status.lower()

        rows += f"""
        <tr>
            <td>{name}</td>
            <td>{detail}</td>
            <td class="{status_class}">{status}</td>
            <td>{timestamp}</td>
        </tr>
        """

    page = f"""
    <!DOCTYPE html>
    <html>
    <head>
        <title>PySentinel Status Dashboard</title>

        <meta http-equiv="refresh" content="{refresh_seconds}">

        <style>
            body {{
                font-family: Arial, sans-serif;
                background: #f4f6f9;
                padding: 30px;
            }}

            h1 {{
                text-align: center;
                color: #263238;
            }}

            p {{
                text-align: center;
                color: #555;
            }}

            table {{
                width: 100%;
                border-collapse: collapse;
                background: white;
                margin-top: 25px;
            }}

            th, td {{
                padding: 14px;
                border: 1px solid #ddd;
                text-align: left;
            }}

            th {{
                background: #263238;
                color: white;
            }}

            .ok {{
                color: green;
                font-weight: bold;
            }}

            .warn {{
                color: #d97706;
                font-weight: bold;
            }}

            .fail {{
                color: red;
                font-weight: bold;
            }}
        </style>
    </head>

    <body>

        <h1>PySentinel Status Dashboard</h1>

        <p>Last Checked: {timestamp}</p>

        <p>Automatically refreshes every {refresh_seconds} seconds.</p>

        <table>
            <tr>
                <th>Check</th>
                <th>Details</th>
                <th>Status</th>
                <th>Last Checked</th>
            </tr>

            {rows}

        </table>

    </body>
    </html>
    """

    with open("status.html", "w", encoding="utf-8") as file:
        file.write(page)

    print("\nHTML status page updated: status.html")
def run_monitoring_round(config):

    checks = create_checks(config)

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

    return results
def log_alert(message):
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    with open("alerts.log", "a", encoding="utf-8") as file:
        file.write(f"[{timestamp}] {message}\n")
def check_alerts(results, failure_counts, alerted_checks):

    for result in results:

        # Give each website its own identity
        check_id = result.get("url", result["name"])

        check_name = result.get("url", result["name"])

        status = result["status"]

        if status == "FAIL":

            failure_counts[check_id] = (
                failure_counts.get(check_id, 0) + 1
            )

            if failure_counts[check_id] >= 2:

                if check_id not in alerted_checks:

                    print(
                        f"\n🚨 ALERT: {check_name} "
                        f"failed twice consecutively!"
                    )
                    log_alert(
                        f"ALERT: {check_name} failed twice consecutively!"
                    )

                    alerted_checks.add(check_id)

        elif status == "OK":

            if check_id in alerted_checks:

                print(
                    f"\n✅ RECOVERED: {check_name} "
                    f"is working again!"
                )
                log_alert(
                    f"RECOVERED: {check_name} is working again!"
                )

                alerted_checks.remove(check_id)

            failure_counts[check_id] = 0

        else:

            # WARN breaks a consecutive FAIL sequence,
            # but does not count as full recovery.
            failure_counts[check_id] = 0
def watch_mode(config, interval):

    print("\n===================================")
    print("       PySentinel Watch Mode")
    print("===================================")

    print(f"Monitoring interval: {interval} seconds")
    print("Press CTRL + C to stop monitoring.")

    failure_counts = {}
    alerted_checks = set()
    browser_opened = False

    try:

        while True:

            print("\nStarting a new monitoring round...")

            results = run_monitoring_round(config)

            generate_status_page(results, interval)

            if not browser_opened:
                status_path = Path("status.html").resolve()
                webbrowser.open(status_path.as_uri())
                browser_opened = True

            check_alerts(results, failure_counts, alerted_checks)

            print(f"\nNext monitoring round in {interval} seconds...")

            time.sleep(interval)

    except KeyboardInterrupt:

        print("\n\nPySentinel monitoring stopped.")
        print("Thank you for using PySentinel!")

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
    parser.add_argument(
        "command",
        nargs="?",
        choices=["watch"],
        help="Run continuous monitoring"
    )

    parser.add_argument(
        "--every",
        type=int,
        default=60,
        help="Monitoring interval in seconds"
    )

    args = parser.parse_args()

    if args.summary:
        print_summary()
        return

    if args.uptime_report:
        print_uptime_report()
        return

    # Week 4: Watch mode
    if args.command == "watch":

        if args.every < 1:
            parser.error("--every must be at least 1 second")

        config = load_config()

        watch_mode(config, args.every)

        return

    # Normal one-time monitoring
    config = load_config()

    run_monitoring_round(config)

if __name__ == "__main__":
    main()