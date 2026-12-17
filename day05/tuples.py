# 튜플: 괄호 (). 만든 뒤에는 바꿀 수 없다
point = (3, 7)
print(point[0], point[1])

# 언패킹: 여러 이름표를 한 번에 붙이기
x, y = point
print("x =", x, "y =", y)

date, time = "2026-12-08 09:15:02".split(" ")
print(date)
print(time)

# 값 바꾸기
a = 1
b = 2
a, b = b, a
print(a, b)