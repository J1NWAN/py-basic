problems = []
with open("day04/app.log", encoding="utf-8") as f:
    for line in f:
        date, time, level, service, message = line.strip().split(" ", 4)
        if level == "WARN" or level == "ERROR":
            problems.append((time, level, service))

for time, level, service in problems:
    print(f"{time} {level:<5} {service}")

payment = 0
for time, level, service in problems:
    if service == "payment":
        payment = payment + 1
print(f"문제 {len(problems)}건 중 payment {payment}건")