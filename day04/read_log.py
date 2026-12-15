error_count = 0

with open("day04/app.log", encoding="utf-8") as f:
    for line in f:
        line = line.strip()
        if "ERROR" in line:
            error_count = error_count + 1
            print("에러 발견:", line)

print(f"에러는 총 {error_count}건입니다.")