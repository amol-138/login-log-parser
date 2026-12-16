import csv
import json
import re
import argparse

from collections import Counter
from datetime import datetime, timedelta

FAILURE_THRESHOLD = 5
TIME_WINDOW_MINUTES = 2

def get_arguments():
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--format",
        choices=["custom", "linux"],
        default="custom",
        help="Choose the log format",
    )
    return parser.parse_args()

custom_pattern = re.compile(
    r"(?P<timestamp>\d{4}-\d{2}-\d{2} \d{2}:\d{2}:\d{2}) "
    r"user=(?P<username>\w+) "
    r"ip=(?P<ip>[\d.]+) "
    r"status=(?P<status>SUCCESS|FAILED)"
)

linux_auth_pattern = re.compile(
    r"(?P<timestamp>[A-Z][a-z]{2}\s+\d{1,2}\s+\d{2}:\d{2}:\d{2}) "
    r"\S+ sshd\[\d+\]: "
    r"(?P<status>Failed|Accepted) password for "
    r"(?:invalid user )?"
    r"(?P<username>\w+) from "
    r"(?P<ip>\d{1,3}(?:\.\d{1,3}){3})"
)


def parse_linux_auth_line(line):
    match = linux_auth_pattern.search(line)
    if not match:
        return None

    record = match.groupdict()
    log_datetime = datetime.strptime(
        f"{datetime.now().year} {record['timestamp']}",
        "%Y %b %d %H:%M:%S",
    )
    record["timestamp"] = log_datetime.strftime("%Y-%m-%d %H:%M:%S")
    record["status"] = "SUCCESS" if record["status"] == "Accepted" else "FAILED"
    return record

def detect_suspicious_ips(failed_logins):
    failed_by_ip = {}

    for record in failed_logins:
        ip = record["ip"]
        if ip not in failed_by_ip:
            failed_by_ip[ip] = []
        failed_by_ip[ip].append(record["datetime"])

    suspicious_ips = []

    for ip, timestamps in failed_by_ip.items():
        timestamps.sort()

        for i in range(len(timestamps)):
            window = timestamps[i:i + FAILURE_THRESHOLD]

            if len(window) == FAILURE_THRESHOLD:
                time_difference = window[-1] - window[0]

                if time_difference <= timedelta(minutes=TIME_WINDOW_MINUTES):
                    suspicious_ips.append(ip)
                    break

    return suspicious_ips
def main():
    args = get_arguments()

    records = []
    failed_logins = []
    successful = 0
    failed = 0
    invalid = 0

    log_file = (
        "sample_auth.log"
        if args.format == "custom"
        else "sample_linux_auth.log"
    )

    try:
        with open(log_file, "r") as file:
            lines = file.readlines()

            if not lines:
                print("The log file is empty.")
                return

            file.seek(0)

            for line in file:
                line = line.strip()

                if args.format == "linux":
                    record = parse_linux_auth_line(line)
                else:
                    match = custom_pattern.match(line)
                    record = match.groupdict() if match else None

                if record:
                    records.append(record)

                    if record["status"] == "SUCCESS":
                        successful += 1
                    else:
                        record["datetime"] = datetime.strptime(
                            record["timestamp"], "%Y-%m-%d %H:%M:%S"
                        )
                        failed_logins.append(record)
                        failed += 1
                else:
                    invalid += 1
                    print(f"Warning: Could not read this log line: {line}")

    except FileNotFoundError:
        print("Error: The log file could not be found.")
        return

    except PermissionError:
        print("Error: You do not have permission to read this log file.")
        return

    failed_ip_counts = Counter(
        record["ip"] for record in failed_logins
    )

    suspicious_ips = detect_suspicious_ips(failed_logins)

    with open("alerts.csv", "w", newline="") as csvfile:
        writer = csv.writer(csvfile)
        writer.writerow(["Suspicious IP"])
        for ip in suspicious_ips:
            writer.writerow([ip])

    with open("alerts.json", "w") as jsonfile:
        json.dump({"suspicious_ips": suspicious_ips}, jsonfile, indent=4)

    print("\nSUSPICIOUS IP ADDRESSES:")

    if suspicious_ips:
        for ip in suspicious_ips:
            print(f"{ip} - Suspicious activity detected!")
    else:
        print("No suspicious activity detected.")

    print("\nTOP 5 IPs WITH FAILED LOGINS:")

    for ip, count in failed_ip_counts.most_common(5):
        print(ip, count)

    print("\n" + "=" * 42)
    print(f"{'LOGIN LOG SUMMARY':^42}")
    print("=" * 42)

    print(f"{'Total valid records:':<28} {len(records):>10}")
    print(f"{'Successful logins:':<28} {successful:>10}")
    print(f"{'Failed logins:':<28} {failed:>10}")
    print(f"{'Invalid records:':<28} {invalid:>10}")

    print("=" * 42)


if __name__ == "__main__":
    main()