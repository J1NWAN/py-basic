# ==============================================================
# Day 5 | problems.py — 실습 과제: WARN/ERROR 줄을 튜플 리스트로 모으고 payment 건수 세기
# 실행 방법 : (반드시 저장소 루트에서) uv run day05/problems.py   ※ day04/app.log 를 읽음
# 실행 결과 :
#   09:15:02 ERROR payment
#   09:20:33 WARN  auth
#   10:11:47 ERROR api
#   11:30:18 WARN  payment
#   13:03:27 ERROR payment
#   14:03:41 WARN  auth
#   문제 6건 중 payment 3건
# ==============================================================

# 문제(WARN/ERROR) 정보를 담을 빈 리스트 (출력 없음)
problems = []
# 로그 파일을 UTF-8로 연다
with open("day04/app.log", encoding="utf-8") as f:
    # 한 줄씩 반복
    for line in f:
        # 줄바꿈 제거 → 공백 기준 최대 4번 자르기 → 5개 변수로 언패킹
        date, time, level, service, message = line.strip().split(" ", 4)
        # 레벨이 WARN 이거나 ERROR 이면
        if level == "WARN" or level == "ERROR":
            # (시각, 레벨, 서비스) 튜플을 리스트에 추가 (총 6개)
            problems.append((time, level, service))

# 리스트의 각 튜플을 세 변수로 언패킹하며 반복
for time, level, service in problems:
    # {level:<5}: 5칸 왼쪽 정렬이라 "WARN" 뒤에 공백 하나가 더 붙어 열이 맞춰진다 → 출력: 09:15:02 ERROR payment (6줄)
    print(f"{time} {level:<5} {service}")

# payment 서비스 문제 개수를 셀 변수 (출력 없음)
payment = 0
# 다시 문제 리스트를 반복
for time, level, service in problems:
    # 서비스가 payment 이면
    if service == "payment":
        # 개수 1 증가 (09:15:02, 11:30:18, 13:03:27 → 3건)
        payment = payment + 1
# 전체 문제 수와 payment 문제 수 출력 → 출력: 문제 6건 중 payment 3건
print(f"문제 {len(problems)}건 중 payment {payment}건")
