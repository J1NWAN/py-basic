# ==============================================================
# Day 6 | counting.py — 딕셔너리 + get(키, 0)으로 항목별 개수 세기 (과정을 단계별로 출력)
# 실행 방법 : uv run day06/counting.py
# 실행 결과 :
#   INFO None 0
#   INFO  넣은 뒤: {'INFO': 1}
#   INFO 1 1
#   INFO  넣은 뒤: {'INFO': 2}
#   ERROR None 0
#   ERROR 넣은 뒤: {'INFO': 2, 'ERROR': 1}
#   WARN None 0
#   WARN  넣은 뒤: {'INFO': 2, 'ERROR': 1, 'WARN': 1}
#   INFO 2 2
#   INFO  넣은 뒤: {'INFO': 3, 'ERROR': 1, 'WARN': 1}
#   ERROR 1 1
#   ERROR 넣은 뒤: {'INFO': 3, 'ERROR': 2, 'WARN': 1}
#   최종: {'INFO': 3, 'ERROR': 2, 'WARN': 1}
# ==============================================================

# 셀 대상인 레벨 6개 (INFO 3, ERROR 2, WARN 1) (출력 없음)
levels = ["INFO", "INFO", "ERROR", "WARN", "INFO", "ERROR"]

# 개수를 저장할 빈 딕셔너리 (출력 없음)
counts = {}
# 레벨을 하나씩 꺼내 6번 반복
for level in levels:
    # get(키)는 키가 없으면 None, get(키, 0)은 없으면 0 → 첫 바퀴 출력: INFO None 0
    print(level, counts.get(level), counts.get(level, 0))
    # 현재 개수(없으면 0)에 1을 더해 다시 저장 — 처음 보는 키도 에러 없이 1로 시작
    counts[level] = counts.get(level, 0) + 1
    # 레벨을 5칸 왼쪽 정렬해 갱신된 딕셔너리 출력 → 첫 바퀴 출력: INFO  넣은 뒤: {'INFO': 1}
    print(f"{level:<5} 넣은 뒤: {counts}")

# 반복이 끝난 뒤 최종 결과 → 출력: 최종: {'INFO': 3, 'ERROR': 2, 'WARN': 1}
print("최종:", counts)
