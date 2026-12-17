lines = []
with open("day04/app.log", encoding="utf-8") as f:
    for line in f:
        lines.append(line.strip())

print("전체 줄 수:", len(lines))
print("첫 줄:", lines[0])
print("마지막 줄:", lines[-1])

errors = []
for line in lines:
    date, time, level, service, message = line.split(" ", 4)
    if level == "ERROR":
        errors.append((time, service, message))

print("에러 목록:")
for i, (time, service, message) in enumerate(errors, start=1):
    print(f"    {i}. {time} [{service}] {message}")