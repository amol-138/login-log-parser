try:
  with open("missing_file.log", "r") as file:
    print(file.read())
except FileNotFoundError:
  print("Error: The log file could not be found.")