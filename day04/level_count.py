info = 0
warn = 0
error = 0

with open("day04/app.log", encoding="utf-8") as f:
    for line in f:
        parts = line.strip().split(" ", 4)
        level = parts[2]
        if level == "INFO":
            info = info + 1
        elif level == "WARN":
            warn = warn + 1
            print("경고 시각:", parts[1])
        elif level == "ERROR":
            error = error + 1

print(f"INFO {info}건, WARN {warn}건, ERROR {error}건")