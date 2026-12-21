# ==============================================================
# Day 2 | variables.py — 변수 만들기와 4가지 기본 자료형(str, int, float, bool)
# 실행 방법 : uv run day02/variables.py
# 실행 결과 :
#   지민
#   31
#   지민 31 172.5 True
#   <class 'str'>
#   <class 'int'>
#   <class 'float'>
#   <class 'bool'>
#   내년 나이: 32
# ==============================================================

# 변수 만들기: 이름 = 값
# 문자열(str) "지민"을 name에 저장한다 (출력 없음)
name = "지민"
# 정수(int) 31을 age에 저장한다 (출력 없음)
age = 31
# 소수(float) 172.5를 height에 저장한다 (출력 없음)
height = 172.5
# 참/거짓(bool) 값 True를 is_developer에 저장한다 (출력 없음)
is_developer = True

# name에 들어 있는 값을 출력한다 → 출력: 지민
print(name)
# age에 들어 있는 값을 출력한다 → 출력: 31
print(age)
# 여러 변수를 쉼표로 넘기면 공백으로 구분해 한 줄에 출력 → 출력: 지민 31 172.5 True
print(name, age, height, is_developer)

# type()은 값의 종류(자료형)를 알려 준다
# 문자열 → 출력: <class 'str'>
print(type(name))
# 정수 → 출력: <class 'int'>
print(type(age))
# 소수 → 출력: <class 'float'>
print(type(height))
# 참/거짓 → 출력: <class 'bool'>
print(type(is_developer))

# 같은 변수에 다른 값을 다시 넣을 수 있다
# 오른쪽(31 + 1 = 32)을 먼저 계산한 뒤 age에 다시 저장한다 (출력 없음)
age = age + 1
# 바뀐 age 값을 출력한다 → 출력: 내년 나이: 32
print("내년 나이:", age)
