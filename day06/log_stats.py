from collections import Counter

records = []
with open("day04/app.log", encoding="utf-8") as f:
    for line in f:
        date, time, level, service, message = line.strip().split(" ", 4)
        records.append({"time": time, "level": level, "service": service, "message": message})

# 1) 레벨별 건수 (딕셔너리로 직접 세기)
by_level = {}
for r in records:
    by_level[r["level"]] = by_level.get(r["level"], 0) + 1
print("레벨별:", by_level)

# 2) 서비스별 건수 (Counter로 세기)
by_service = Counter(r["service"] for r in records)
print("서비스별:", by_service.most_common())

# 3) 에러 메세지만 (리스트 컴프리헨션)
error_messages = [r["message"] for r in records if r["level"] == "ERROR"]
print("에러 메세지:", error_messages)

# 4) 등장한 사용자 (세트)
users = set()
for r in records:
    if "user=" in r["message"]:
        users.add(r["message"].split("user=")[1])
print("사용자:", sorted(users))