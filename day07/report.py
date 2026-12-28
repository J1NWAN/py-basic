# Day 7 미니 프로젝트: 로그 리포트
from collections import Counter

LOG_PATH = "day07/server.log"
REPORT_PATH = "day07/report.txt"

# ---------- 1단계: 읽어서 딕셔너리 리스트로 ----------
records = []
skipped = 0
with open("day07/server.log", encoding="utf-8") as f:
    for line in f:
        line = line.strip()
        if not line:  # 빈 줄
            skipped = skipped + 1
            continue

        parts = line.split(" ", 4)
        if len(parts) < 5:  # 형식이 깨진 줄
            skipped = skipped + 1
            continue

        date, time, level, service, message = parts
        records.append(
            {
                "date": date,
                "time": time,
                "level": level,
                "service": service,
                "message": message,
            }
        )

# ---------- 2단계: 세기 ----------
by_level = {}
by_hour = {}
by_service_error = {}
users = set()

for r in records:
    by_level[r["level"]] = by_level.get(r["level"], 0) + 1
    by_hour[r["time"][:2]] = by_hour.get(r["time"][:2], 0) + 1

    if r["level"] == "ERROR":
        by_service_error[r["service"]] = by_service_error.get(r["service"], 0) + 1

    if "user=" in r["message"]:
        users.add(r["message"].split("user=")[1])

errors = [r for r in records if r["level"] == "ERROR"]
total = len(records)

# ---------- 3단계: 리포트 글자 만들기 ----------
lines = []
lines.append("=" * 40)
lines.append(f"로그 리포트 ({records[0]['date']})")
lines.append("=" * 40)
lines.append(f"기간: {records[0]['time']} ~ {records[-1]['time']}")
lines.append(f"전체: {total}건 (건너뛴 줄 {skipped}개)")
lines.append("")
lines.append("[레벨별]")

for level in ["INFO", "WARN", "ERROR"]:
    count = by_level.get(level, 0)
    lines.append(f"   {level:<5} {count:>3}건 ({count / total * 100:.1f}%)")
lines.append("")
