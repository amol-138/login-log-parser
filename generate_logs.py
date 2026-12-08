import random
from datetime import datetime, timedelta

usernames = ["mahmud", "amina", "john", "fatima", "david"]

statuses = ["SUCCESS", "FAILED"]

start_time = datetime(2026, 12, 3, 8, 0, 0)

with open("sample_auth.log", "w") as file:

 for i in range(50):
  timestamp = start_time + timedelta(minutes=i)

  username = random.choice(usernames)
  ip = f"192.168.1.{random.randint(1,245)}"
  status= random.choice(statuses)

  file.write(f"{timestamp} user={username} ip={ip} status={status}\n")

  print(f"{timestamp} user={username} ip={ip} status={status}")