numbers = [1,2,3,4,5,6]

# for 문으로 제곱 리스트 만들기
squares = []
for n in numbers:
    squares.append(n * n)
print(squares)

# 같은 일을 한 줄로: 리스트 컴프리헨션
squares2 = [n * n for n in numbers]
print(squares2)

# 조건 붙이기: 짝수만
evens = [n for n in numbers if n % 2 == 0]
print(evens)

# 딕셔너리 컴프리헨션
names = ["kim", "lee", "park"]
lengths = {name: len(name) for name in names}
print(lengths)