# ==============================================================
# Day 6 | comprehension.py — for 문을 한 줄로: 리스트 컴프리헨션, 조건 필터, 딕셔너리 컴프리헨션
# 실행 방법 : uv run day06/comprehension.py
# 실행 결과 :
#   [1, 4, 9, 16, 25, 36]
#   [1, 4, 9, 16, 25, 36]
#   [2, 4, 6]
#   {'kim': 3, 'lee': 3, 'park': 4}
# ==============================================================

# 1~6 숫자 리스트 (출력 없음)
numbers = [1,2,3,4,5,6]

# for 문으로 제곱 리스트 만들기
# 결과를 담을 빈 리스트 (출력 없음)
squares = []
# 숫자를 하나씩 꺼내
for n in numbers:
    # 제곱(n × n)을 리스트에 추가
    squares.append(n * n)
# → 출력: [1, 4, 9, 16, 25, 36]
print(squares)

# 같은 일을 한 줄로: 리스트 컴프리헨션
# [만들 값 for 변수 in 반복할 것] — 위 4줄과 결과가 똑같다 (출력 없음)
squares2 = [n * n for n in numbers]
# → 출력: [1, 4, 9, 16, 25, 36]
print(squares2)

# 조건 붙이기: 짝수만
# 뒤에 if 를 붙이면 조건이 참인 값만 담긴다 (출력 없음)
evens = [n for n in numbers if n % 2 == 0]
# → 출력: [2, 4, 6]
print(evens)

# 딕셔너리 컴프리헨션
# 이름 리스트 (출력 없음)
names = ["kim", "lee", "park"]
# {키: 값 for ...} — 이름을 키로, 글자 수를 값으로 하는 딕셔너리 (출력 없음)
lengths = {name: len(name) for name in names}
# → 출력: {'kim': 3, 'lee': 3, 'park': 4}
print(lengths)
