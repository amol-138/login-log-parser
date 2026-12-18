LogSentry – Login Log Parser and Brute-Force Detector

Project Overview

LogSentry is a Python-based security log analysis project that reads authentication logs, identifies failed login attempts, detects suspicious activity and displays security insights through a Streamlit dashboard.

The project demonstrates how Python can help analyse authentication data and identify potentially suspicious login patterns.

Features

- Parses custom authentication logs.
- Supports Linux SSH authentication logs.
- Detects repeated failed login attempts.
- Identifies suspicious IP addresses.
- Displays the top IP addresses with failed logins.
- Exports alerts to CSV and JSON.
- Includes automated tests using pytest.
- Provides an interactive Streamlit dashboard.
- Visualises failed logins over time.
- Displays flagged IP addresses and security alerts.
- Accepts uploaded authentication log files.

Technologies Used

- Python
- Regular Expressions (Regex)
- Streamlit
- Pandas
- Pytest
- Git and GitHub
- Visual Studio Code

Project Setup

1. Install Python.
2. Clone or download this repository.
3. Open the project folder in Visual Studio Code.
4. Open the terminal.
5. Install the required packages:

python -m pip install streamlit pandas pytest

Running the Log Parser

For custom authentication logs:

python logsentry.py --format custom

For Linux authentication logs:

python logsentry.py --format linux

Running the Dashboard

Start the Streamlit dashboard:

python -m streamlit run dashboard.py

Open the local URL displayed in the terminal.

Choose the log format and upload either "sample_auth.log" or "sample_linux_auth.log".

The dashboard displays:

- Total login attempts.
- Failed login attempts.
- Security alerts.
- Failed login activity over time.
- Flagged IP addresses.

Running Automated Tests

python -m pytest -v

Generated Alert Files

The program generates:

- "alerts.csv"
- "alerts.json"

These files contain detected suspicious IP addresses.

Incident Report

See "INCIDENT.md" (INCIDENT.md) for the incident summary, timeline, potential impact and security recommendations based on the generated sample data.

Week 4: Dashboard and Incident Summary

This update introduces an interactive Streamlit dashboard for visualising login activity and security alerts.

New Features

- Upload authentication log files.
- Display login statistics using summary metrics.
- Visualise failed logins over time using a chart.
- Display suspicious IP addresses in an alerts table.
- Support both custom and Linux authentication log formats.
- Provide an incident summary with security recommendations.

Screenshots

### Custom Dashboard

![Custom Dashboard](screenshots/custom-dashboard.png)

### Linux Dashboard

![Linux Dashboard](screenshots/linux-dashboard.png)

### Flagged IP Address

![Flagged IP](screenshots/flagged-ip.png)

Legal and Ethical Note

This project uses generated sample authentication logs for educational purposes. Only analyse systems and logs you own or have explicit permission to access. Unauthorised access and attacks are illegal.
