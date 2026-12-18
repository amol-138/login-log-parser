import streamlit as st
import pandas as pd

from datetime import datetime

from logsentry import (
    custom_pattern,
    parse_linux_auth_line,
    detect_suspicious_ips,
)

st.set_page_config(
    page_title="LogSentry Dashboard",
    page_icon="🔐",
    layout="wide",
)

st.title("🔐 LogSentry Security Dashboard")
st.write("Upload an authentication log to analyse login activity.")

log_format = st.selectbox(
    "Choose log format",
    ["custom", "linux"],
)

uploaded_file = st.file_uploader(
    "Upload your authentication log",
    type=["log", "txt"],
)

if uploaded_file is not None:
    content = uploaded_file.getvalue().decode(
        "utf-8", errors="replace"
    )

    records = []
    failed_logins = []
    invalid = 0

    for line in content.splitlines():
        line = line.strip()

        try:
            if log_format == "linux":
                record = parse_linux_auth_line(line)
            else:
                match = custom_pattern.match(line)
                record = match.groupdict() if match else None

            if record:
                record["datetime"] = datetime.strptime(
                    record["timestamp"],
                    "%Y-%m-%d %H:%M:%S",
                )
                records.append(record)

                if record["status"] == "FAILED":
                    failed_logins.append(record)
            else:
                invalid += 1

        except ValueError:
            invalid += 1

    suspicious_ips = detect_suspicious_ips(failed_logins)

    total_logins = len(records)
    total_failures = len(failed_logins)

    col1, col2, col3 = st.columns(3)

    col1.metric("Total Logins", total_logins)
    col2.metric("Failed Logins", total_failures)
    col3.metric("Security Alerts", len(suspicious_ips))

    st.subheader("Failed Logins Over Time")

    if failed_logins:
        df = pd.DataFrame(failed_logins)

        df["minute"] = df["datetime"].dt.floor("min")

        chart_data = (
            df.groupby("minute")
            .size()
            .reset_index(name="Failed Logins")
            .set_index("minute")
        )

        st.line_chart(chart_data)
    else:
        st.info("No failed logins found.")

    st.subheader("Flagged IP Addresses")

    if suspicious_ips:
        alert_data = []

        for ip in suspicious_ips:
            count = sum(
                1 for record in failed_logins
                if record["ip"] == ip
            )

            alert_data.append({
                "IP Address": ip,
                "Failed Attempts": count,
                "Alert": "Suspicious activity detected",
            })

        st.dataframe(
            pd.DataFrame(alert_data),
            use_container_width=True,
        )
    else:
        st.info("No suspicious IP addresses detected.")

    st.caption(f"Invalid log lines: {invalid}")

else:
    st.info("Upload a sample log file to get started.")