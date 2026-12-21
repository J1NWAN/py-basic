# ==============================================================
# Day 5 | log_list.py — app.log 를 리스트에 담고, ERROR 줄만 튜플로 모아 번호 붙여 출력
# 실행 방법 : (반드시 저장소 루트에서) uv run day05/log_list.py   ※ day04/app.log 를 읽음
# 실행 결과 :
#   전체 줄 수: 12
#   첫 줄: 2026-12-08 09:01:12 INFO api 서버 시작
#   마지막 줄: 2026-12-08 14:20:00 INFO api 서버 상태 정상
#   에러 목록:
#       1. 09:15:02 [payment] 결제 시간 초과
#       2. 10:11:47 [api] 데이터베이스 연결 실패
#       3. 13:03:27 [payment] 카드 승인 거절
# ==============================================================

# 로그 줄들을 담을 빈 리스트 (출력 없음)
lines = []
# Day 4 폴더의 로그 파일을 UTF-8로 연다
with open("day04/app.log", encoding="utf-8") as f:
    # 파일의 각 줄을 반복
    for line in f:
        # 줄바꿈을 없앤 문자열을 리스트 맨 뒤에 추가 (12줄 모두 저장)
        lines.append(line.strip())

# 리스트 길이 = 로그 줄 수 → 출력: 전체 줄 수: 12
print("전체 줄 수:", len(lines))
# 0번 항목 = 첫 줄 → 출력: 첫 줄: 2026-12-08 09:01:12 INFO api 서버 시작
print("첫 줄:", lines[0])
# -1번 항목 = 마지막 줄 → 출력: 마지막 줄: 2026-12-08 14:20:00 INFO api 서버 상태 정상
print("마지막 줄:", lines[-1])

# 에러 정보를 담을 빈 리스트 (출력 없음)
errors = []
# 저장해 둔 각 줄을 다시 반복
for line in lines:
    # split 결과 5조각을 언패킹으로 5개 변수에 한 번에 나눠 담는다
    date, time, level, service, message = line.split(" ", 4)
    # 레벨이 ERROR 인 줄만
    if level == "ERROR":
        # (시각, 서비스, 메시지) 튜플 하나로 묶어 리스트에 추가 (총 3개)
        errors.append((time, service, message))

# 제목 출력 → 출력: 에러 목록:
print("에러 목록:")
# enumerate(..., start=1)로 번호를 1부터 붙이고, 튜플은 괄호로 바로 언패킹
for i, (time, service, message) in enumerate(errors, start=1):
    # 앞에 공백 4칸 들여쓰기 → 출력: "    1. 09:15:02 [payment] 결제 시간 초과" (3줄)
    print(f"    {i}. {time} [{service}] {message}")
