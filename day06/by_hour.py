by_hour = {}
with open("day04/app.log", encoding="utf-8") as f:
    for line in f:
        date, time, level, service, message = line.strip().split(" ", 4)
        hour = time[:2]
        by_hour[hour] = by_hour.get(hour, 0) + 1

for hour, count in sorted(by_hour.items()):
    print(f"{hour}시: {'#' * count} {count}건")