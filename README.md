Login Log Parser

Project Overview

The Login Log Parser is a Python program that reads authentication log files, extracts login information, and summarizes login activities.

It identifies successful logins, failed login attempts, and invalid log records using Python and Regular Expressions.

Features

- Reads authentication log files.
- Extracts login details using Regular Expressions.
- Identifies successful login attempts.
- Identifies failed login attempts.
- Detects invalid log records.
- Generates a summary of login activities.

Technologies Used

- Python
- Regular Expressions (Regex)
- Visual Studio Code (VS Code)
- Git and GitHub

How to Run the Project

1. Make sure Python is installed on your computer.
2. Open the project folder in Visual Studio Code.
3. Open the terminal in VS Code.
4. Run the following command:

python logsentry.py

The program will read the authentication log file and display a summary of login activities.

Sample Output

LOGIN SUMMARY

- Total valid records: 50
- Successful logins: 20
- Failed logins: 30
- Invalid records: 0

Legal and Ethical Note

Scanning or attacking systems you do not own or have written permission to test is illegal. This project uses only generated sample logs for educational purposes.

## Week 2: Detecting Repeated Failed Logins

This update detects suspicious login activity by identifying IP addresses with 5 or more failed login attempts within a 2-minute window.

### Features

- Counts failed logins per IP address.
- Displays the top 5 IP addresses with failed logins.
- Flags suspicious login activity.
- Uses configurable failure thresholds and time windows.
- Includes automated tests using pytest.

### Running the Project

Run:

    python logsentry.py

### Running Tests

Run:

    python -m pytest -v

Week 3: Linux Authentication Log Support and Alert Export

This update extends LogSentry to support multiple authentication log formats and export suspicious login alerts.

New Features

- Supports the original custom authentication log format.
- Supports realistic Linux SSH authentication log formats.
- Allows users to select a format using the "--format" command-line option.
- Handles missing and empty log files.
- Displays warnings for unreadable log lines.
- Detects suspicious IP addresses based on repeated failed login attempts.
- Exports suspicious IP alerts to "alerts.csv" and "alerts.json".
- Displays a clean login summary table in the terminal.
- Includes automated tests using pytest.

Running the Project

For custom logs:

python logsentry.py --format custom

For Linux authentication logs:

python logsentry.py --format linux

Running Tests

python -m pytest -v

Alert Files

The program automatically generates:

- "alerts.csv"
- "alerts.json"

These files contain detected suspicious IP addresses.

Ethical Use

This project uses generated sample authentication logs. Only analyse systems and logs you own or have permission to access.
