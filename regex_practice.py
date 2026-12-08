import re
text = "2026-12-02 08:15:22 user=mahmud ip=192.168.1.10 status=SUCCESS"

pattern =( r"(?P<timestamp>\d{4}-\d{2}-\d{2} \d{2}:\d{2}:\d{2}) "
          r"user=(?P<username>\w+) "
          r"ip=(?P<ip>[\d.]+) "
          r"status=(?P<status>\w+)"
)
result= re.search(pattern, text)
if result:
 record = result.groupdict()
print(record)