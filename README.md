# PySentinel – Automated Web Intelligence & System Monitor

PySentinel is a Python-based monitoring tool developed to monitor system health and website availability. It checks disk space, folder sizes, large files, and website uptime using configurable thresholds.

The application records monitoring history, detects website connection errors, generates uptime reports, and provides scheduled monitoring with alerts and an HTML status dashboard.

## Features

### 1. System Health Monitoring
- Disk space monitoring
- Folder size monitoring
- Large file detection
- Configurable monitoring thresholds using JSON
- OK, WARN, and FAIL status indicators
- Coloured terminal output

### 2. Monitoring History
- Monitoring history stored in JSON
- Retains the latest 50 monitoring runs
- Failure summary report

### 3. Website Uptime Monitoring
- Checks website availability using Python Requests
- Measures website response time
- Identifies slow websites
- Handles timeout and connection errors
- Records website results in a CSV file
- Generates uptime percentage reports
- Calculates average response time for each website

### 4. Scheduled Monitoring and Alerts
- Runs monitoring checks continuously at configurable intervals
- Supports graceful termination using CTRL + C
- Tracks consecutive failures for each monitoring check
- Generates an alert after two consecutive failures
- Displays recovery notifications when a failed check returns to OK
- Records alerts and recovery messages in `alerts.log`

### 5. HTML Status Dashboard
- Automatically generates an HTML status page after each monitoring round
- Displays monitoring results in a structured table
- Uses different colours for OK, WARN, and FAIL statuses
- Displays the last-checked timestamp
- Automatically refreshes to show updated results
- Opens the dashboard in the default web browser

### 6. Automated Testing
- Uses pytest for automated testing
- Tests disk-space and folder-size threshold logic
- Tests consecutive failure alert behaviour
- Tests uptime report calculations
- Tests website connection failures using mocked network requests

## Project Structure

```text
PySentinel/
│
├── checks.py
├── config.py
├── config.json
├── main.py
├── monitor.py
├── test_checks.py
├── health_log.txt
├── uptime.csv
├── requirements.txt
└── README.md
```

Additional files generated during execution:

- `history.json` – Stores monitoring history locally.
- `alerts.log` – Stores alert and recovery messages.
- `status.html` – Generated HTML monitoring dashboard.

Note: Local monitoring history and runtime files are excluded from Git tracking where appropriate.

## Requirements

- Python 3
- Requests
- pytest

Install the required packages:

```bash
pip install -r requirements.txt
```

## How to Run

Clone the repository:

```bash
git clone https://github.com/AAROSHMI-BS/PySentinel.git
```

Navigate into the project folder:

```bash
cd PySentinel
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Run the monitoring tool:

```bash
python main.py
```

This runs system health checks and website availability checks together.

## Scheduled Monitoring

Start continuous monitoring with a 60-second interval:

```bash
python main.py watch --every 60
```

The application repeatedly executes monitoring checks and updates the HTML dashboard.

Press `CTRL + C` to stop monitoring safely.

You can customise the interval:

```bash
python main.py watch --every 10
```

## View Failure Summary

```bash
python main.py --summary
```

Displays the number of failures recorded for each monitoring check.

## View Website Uptime Report

```bash
python main.py --uptime-report
```

Displays the uptime percentage, average response time, and total number of checks for each monitored website using the recorded CSV data.

## Configuration

Modify `config.json` to customise the monitoring settings.

| Configuration | Description |
|---|---|
| `min_free_percent` | Minimum free disk space percentage before a warning |
| `fail_free_percent` | Free disk space percentage that triggers failure |
| `max_folder_mb` | Folder size threshold for warnings |
| `fail_folder_mb` | Folder size threshold for failures |
| `max_file_mb` | Large file size threshold for warnings |
| `fail_file_mb` | Large file size threshold for failures |
| `folders_to_watch` | List of folders to monitor |
| `sites` | List of websites to check |
| `slow_response_ms` | Response-time threshold for slow websites |

## Running Automated Tests

Run the test suite using:

```bash
pytest -v
```

The tests verify:

- Disk-space threshold behaviour
- Folder-size threshold behaviour
- Consecutive failure alerts and recovery
- Website uptime calculations
- Website connection failure handling using mocked network requests

The website failure test uses mocking to avoid making actual internet requests.

## Technologies Used

- Python
- Object-Oriented Programming
- Requests
- pytest
- unittest.mock
- JSON
- CSV
- HTML and CSS
- OS and file system modules
- Command-line arguments
## Screenshots

### Terminal – Scheduled Monitoring and Alerts

![PySentinel Watch Mode](screenshots/watch-mode.png)

### HTML Status Dashboard

![PySentinel Status Dashboard](screenshots/status-dashboard.png)
## Internship

Developed as part of the SkillMe Remote Python Internship Program.

## Author

**AAROSHMI B S**

GitHub: https://github.com/AAROSHMI-BS