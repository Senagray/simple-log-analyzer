keywords = ["ERROR", "FAILED", "WARNING"]

with open("sample_log.txt", "r") as file:
    logs = file.readlines()

for line in logs:
    for keyword in keywords:
        if keyword in line:
            print(line.strip())
