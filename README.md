# PySentinel – Automated Web Intelligence & System Monitor

PySentinel is a Python-based monitoring tool developed to monitor system health and website availability. It checks disk space, folder sizes, large files, and website uptime using configurable thresholds.

The application records monitoring history, handles website connection errors, and generates reports to help track system health and website performance.

## Features

### System Health Monitoring
- Disk space monitoring
- Folder size monitoring
- Large file detection
- Configurable monitoring thresholds using JSON
- OK, WARN, and FAIL status indicators
- Coloured terminal output

### Monitoring History
- Monitoring history stored in JSON
- Retains the latest 50 monitoring runs
- Failure summary report

### Website Uptime Monitoring
- Checks website availability using Python Requests
- Measures website response time
- Identifies slow websites
- Handles timeout and connection errors
- Records website results in a CSV file
- Generates uptime percentage reports
- Calculates average response time for each website

## Project Structure

```text
PySentinel/
│
├── checks.py
├── config.py
├── config.json
├── main.py
├── monitor.py
├── health_log.txt
├── uptime.csv
├── requirements.txt
└── README.md
```

*Note: `history.json` is generated locally to store monitoring history and is excluded from Git tracking.*

## Requirements

- Python 3
- Requests

Install the required package:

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

## Configuration

Modify `config.json` to customise:

- Disk space thresholds
- Folder size limits
- Large file thresholds
- Folders to monitor
- Websites to check
- Slow website response-time threshold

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

## Technologies Used

- Python
- Object-Oriented Programming
- Requests
- JSON
- CSV
- OS and file system modules
- Command-line arguments

## Internship

Developed as part of the SkillMe Remote Python Internship Program.

## Author

AAROSHMI B S

GitHub: https://github.com/AAROSHMI-BS