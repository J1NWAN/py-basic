# ==============================================================
# Day 4 | compare.py — 비교 연산자(> == != >=)와 논리 연산자(and, or, not)
# 실행 방법 : uv run day04/compare.py
# 실행 결과 :
#   True
#   False
#   True
#   True
#   False
#   True
#   False
#   True
#   False
# ==============================================================

# 비교에 사용할 정수 10 (출력 없음)
a = 10
# 비교에 사용할 정수 3 (출력 없음)
b = 3

# 10 > 3 은 참 → 출력: True
print(a > b)  # 크다
# 10 == 3 은 거짓 (== 는 '같은가?', = 는 '저장') → 출력: False
print(a == b)  # 같다
# 10 != 3 은 참 (다른가?) → 출력: True
print(a != b)  # 다르다
# 10 >= 10 은 참 (같아도 참) → 출력: True
print(a >= 10)  # 크거나 같다

# (10 > 5 → True) and (3 > 5 → False) → 둘 다 참이 아니므로 → 출력: False
print(a > 5 and b > 5)  # 둘 다 참이어야 참
# (10 > 5 → True) or (3 > 5 → False) → 하나가 참이므로 → 출력: True
print(a > 5 or b > 5)  # 하나만 참이어도 참
# not 은 참/거짓을 뒤집는다: not True → 출력: False
print(not a > 5)

# 문자열 "ERROR"를 저장 (출력 없음)
level = "ERROR"
# 문자열도 == 로 비교할 수 있다 → 출력: True
print(level == "ERROR")
# 문자열 비교는 대소문자를 구분한다 ("ERROR" ≠ "error") → 출력: False
print(level == "error")
