# ==============================================================
# Day 4 | level_count.py — 실습 과제: app.log 를 읽어 레벨(INFO/WARN/ERROR)별 건수 세기
# 실행 방법 : (반드시 저장소 루트에서) uv run day04/level_count.py
#            ※ 파일 경로가 "day04/app.log" 라서 다른 폴더에서 실행하면 FileNotFoundError 발생
# 실행 결과 :
#   경고 시각: 09:20:33
#   경고 시각: 11:30:18
#   경고 시각: 14:03:41
#   INFO 6건, WARN 3건, ERROR 3건
# ==============================================================

# INFO 개수를 셀 변수 (출력 없음)
info = 0
# WARN 개수를 셀 변수 (출력 없음)
warn = 0
# ERROR 개수를 셀 변수 (출력 없음)
error = 0

# 로그 파일을 UTF-8(한글)로 열어 f 라는 이름으로 사용, with 블록이 끝나면 자동으로 닫힌다
with open("day04/app.log", encoding="utf-8") as f:
    # 파일을 한 줄씩 읽어 line 에 넣으며 반복 (총 12줄)
    for line in f:
        # 줄 끝의 줄바꿈을 strip()으로 없애고 공백 기준 최대 4번 잘라 5조각 리스트로
        parts = line.strip().split(" ", 4)
        # 2번 조각이 레벨 (INFO / WARN / ERROR)
        level = parts[2]
        # 레벨이 INFO 이면
        if level == "INFO":
            # INFO 개수 1 증가
            info = info + 1
        # 레벨이 WARN 이면
        elif level == "WARN":
            # WARN 개수 1 증가
            warn = warn + 1
            # 경고가 난 시각(1번 조각)을 바로 출력 → 출력: 경고 시각: 09:20:33 (총 3번)
            print("경고 시각:", parts[1])
        # 레벨이 ERROR 이면
        elif level == "ERROR":
            # ERROR 개수 1 증가
            error = error + 1

# 반복이 모두 끝난 뒤 최종 집계 출력 → 출력: INFO 6건, WARN 3건, ERROR 3건
print(f"INFO {info}건, WARN {warn}건, ERROR {error}건")
