# PySentinel – Automated Web Intelligence & System Monitor

PySentinel is a Python-based monitoring tool that checks system disk space, folder sizes, and large files. It uses configurable thresholds to identify potential issues and stores monitoring results for future reference.

## Features

- Disk space monitoring
- Folder size monitoring
- Large file detection
- Configurable thresholds using JSON
- OK, WARN, and FAIL status indicators
- Coloured terminal output
- Monitoring history stored in JSON
- Retains the latest 50 monitoring runs
- Failure summary report

## Project Structure

```text
PySentinel/
│
├── checks.py
├── config.py
├── config.json
├── main.py
├── history.json
├── monitor.py
├── health_log.txt
└── README.md
```

## Requirements

- Python 3
- No external Python packages required

## How to Run

Clone the repository:

```bash
git clone https://github.com/AAROSHMI-BS/PySentinel.git
```

Navigate into the project folder:

```bash
cd PySentinel
```

Run the monitoring tool:

```bash
python main.py
```

## Configuration

Modify `config.json` to customise monitoring thresholds and folders.

## View Failure Summary

```bash
python main.py --summary
```

This displays the number of failures recorded for each monitoring check.

## Technologies Used

- Python
- Object-Oriented Programming
- JSON
- OS and file system modules
- Command-line arguments

## Internship

Developed as part of the SkillMe Remote Python Internship Program.

## Author

AAROSHMI B S

GitHub: https://github.com/AAROSHMI-BS