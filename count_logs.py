total_lines = 0
with open("sample_auth.log", "r") as file:
  for line in file:
    total_lines += 1

print("Total login records: ",
          total_lines)