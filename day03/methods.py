# ==============================================================
# Day 3 | methods.py — 자주 쓰는 문자열 메서드 (strip, lower, upper, replace, split, join ...)
# 실행 방법 : uv run day03/methods.py
# 실행 결과 :   (※ 2~4번째 줄은 앞뒤에 공백 2칸씩이 그대로 남아 있음)
#   Hello, Python World
#     hello, python world
#     HELLO, PYTHON WORLD
#     Hello, Python 세계
#   True
#   True
#   3
#   ['사과', '배', '포도']
#   사과 / 배 / 포도
# ==============================================================

# 앞뒤에 공백이 2칸씩 붙은 문자열 (출력 없음)
text = "  Hello, Python World  "

# strip(): 앞뒤 공백 제거 → 출력: Hello, Python World
print(text.strip())  # 앞뒤 공백 제거
# lower(): 모두 소문자 (공백은 그대로) → 출력: "  hello, python world  "
print(text.lower())  # 모두 소문자
# upper(): 모두 대문자 (공백은 그대로) → 출력: "  HELLO, PYTHON WORLD  "
print(text.upper())  # 모두 대문자
# replace(A, B): A를 B로 바꾼 새 문자열 → 출력: "  Hello, Python 세계  "
print(text.replace("World", "세계"))
# 공백을 먼저 없앤 뒤 "Hello"로 시작하는지 검사 → 출력: True
print(text.strip().startswith("Hello"))
# in 연산자: "Python"이 들어 있나? → 출력: True
print("Python" in text)  # 포함되어 있나?
# count(): "o"가 몇 번 나오나? (Hell'o', Pyth'o'n, W'o'rld) → 출력: 3
print(text.count("o"))  # "o"가 몇 번?

# 쉼표로 구분된 문자열 (CSV 형식) (출력 없음)
csv = "사과,배,포도"
# split(","): 쉼표 기준으로 잘라 리스트로 → 출력: ['사과', '배', '포도']
print(csv.split(","))  # 쉼표로 자르기 -> 리스트
# "구분자".join(리스트): 리스트 항목 사이에 " / "를 넣어 하나의 문자열로 → 출력: 사과 / 배 / 포도
print(" / ".join(["사과", "배", "포도"]))  # 리스트를 이어 붙이기
