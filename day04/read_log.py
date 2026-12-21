# ==============================================================
# Day 4 | read_log.py — 파일 읽기(open, with)로 app.log 에서 ERROR 줄만 찾기
# 실행 방법 : (반드시 저장소 루트에서) uv run day04/read_log.py
#            ※ 경로가 "day04/app.log" 이므로 루트가 아닌 곳에서 실행하면 FileNotFoundError
# 실행 결과 :
#   에러 발견: 2026-12-08 09:15:02 ERROR payment 결제 시간 초과
#   에러 발견: 2026-12-08 10:11:47 ERROR api 데이터베이스 연결 실패
#   에러 발견: 2026-12-08 13:03:27 ERROR payment 카드 승인 거절
#   에러는 총 3건입니다.
# ==============================================================

# 에러 줄 개수를 셀 변수 (출력 없음)
error_count = 0

# 로그 파일을 UTF-8로 열기 — with 블록을 벗어나면 파일이 자동으로 닫힌다
with open("day04/app.log", encoding="utf-8") as f:
    # 파일의 각 줄을 line 에 넣으며 반복 (12줄)
    for line in f:
        # 줄 끝의 줄바꿈(\n)과 앞뒤 공백 제거
        line = line.strip()
        # 줄 안에 "ERROR"라는 글자가 들어 있으면
        if "ERROR" in line:
            # 에러 개수 1 증가
            error_count = error_count + 1
            # 해당 줄 전체를 출력 → 출력: 에러 발견: 2026-12-08 09:15:02 ERROR payment 결제 시간 초과 (총 3줄)
            print("에러 발견:", line)

# 파일을 다 읽은 뒤 총 개수 출력 → 출력: 에러는 총 3건입니다.
print(f"에러는 총 {error_count}건입니다.")
