import re

records = []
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
               failed += 1
        else:
           invalid += 1


  print("\n========== LOGIN LOG SUMMARY ==========")

  print("Total valid records:", len(records))
  print("Successful logins:", successful)
  print("Failed logins:", failed)
  print("Invalid records:", invalid)
  print("========================================")

except FileNotFoundError:
      print("Error: The log file could not be found.")