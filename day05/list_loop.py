names = ["kim", "lee", "park"]
ages = [31, 28, 35]

# 하나씩 꺼내기
for name in names:
    print(name.upper())

# 번호와 함께: enumerate
for i, name in enumerate(names):
    print(i, name)

# 두 리스트를 나란히: zip
for name, age in zip(names, ages):
    print(f"{name}: {age}살")

# 빈 리스트에 조건에 맞는 것만 모으기
adults_over_30 = []
for name, age in zip(names, ages):
    if age >= 30:
        adults_over_30.append(name)
print(adults_over_30)
