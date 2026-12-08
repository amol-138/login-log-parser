from collections import Counter
from datetime import datetime, timedelta
FAILURE_THRESHOLD = 5
TIME_WINDOW_MINUTES = 2

import re

records = []
failed_logins = []
pattern = (
  r"(?P<timestamp>\d{4}-\d{2}-\d{2} \d{2}:\d{2}:\d{2}) "
  r"user=(?P<username>\w+) "
  r"ip=(?P<ip>[\d.]+) "
  r"status=(?P<status>SUCCESS|FAILED)"
)

successful = 0
failed = 0
invalid = 0

try: 
  with open("sample_auth.log", "r") as file:
    for line in file:
        line = line.strip()
        result = re.search(pattern, line)

        if result:
           record = result.groupdict()
           records.append(record)

           if record["status"] == "SUCCESS":
               successful += 1
           elif record["status"] == "FAILED":
               record["datetime"] = datetime.strptime(record["timestamp"], "%Y-%m-%d %H:%M:%S")
               failed_logins.append(record)
               failed += 1
        else:
           invalid += 1

except FileNotFoundError:
    print("Error: The log file could not be found.") 

failed_ip_counts = Counter(record["ip"] for record in failed_logins)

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

suspicious_ips = detect_suspicious_ips(failed_logins)
suspicious_ips = detect_suspicious_ips(failed_logins)

print("\nSUSPICIOUS IP ADDRESSES:")

if suspicious_ips:
    for ip in suspicious_ips:
        print(f"{ip} - Suspicious activity detected!")
else:
    print("No suspicious activity detected.")
    
print("\n TOP 5 IPs WITH FAILED LOGINS:")

for ip, count in failed_ip_counts.most_common(5):
  print(ip, count)
print("\n========== LOGIN LOG SUMMARY ==========")

print("Total valid records:", len(records))
print("Successful logins:", successful)
print("Failed logins:", failed)
print("Invalid records:", invalid)
print("========================================")
