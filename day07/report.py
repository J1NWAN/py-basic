# Day 7 미니 프로젝트: 로그 리포트
from collections import Counter

LOG_PATH = input("로그 파일 경로: ")
REPORT_PATH = input("리포트 파일 경로: ")

# ---------- 1단계: 읽어서 딕셔너리 리스트로 ----------
records = []
skipped = 0
with open(LOG_PATH, encoding="utf-8") as f:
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

lines.append("[시간대별]")
for hour, count in sorted(by_hour.items()):
    lines.append(f"   {hour}시 {'#' * count} {count}")
lines.append("")

lines.append("[서비스별 에러]")
for service, count in Counter(by_service_error).most_common():
    lines.append(f"   {service} {count}건")
lines.append("")

lines.append("[에러 목록]")
for i, r in enumerate(errors, start=1):
    lines.append(f" {i}. {r['time']} [{r['service']} {r['message']}]")
lines.append("")

lines.append(f"[사용자] {', '.join(sorted(users))} ({len(users)}명)")

report = "\n".join(lines)

# ---------- 4단계: 화면 출력 + 파일 저장 ----------
print(report)
with open(REPORT_PATH, "w", encoding="utf-8") as f:
    f.write(report + "\n")
print(f"\n리포트를 {REPORT_PATH} 에 저장했어요.")
