# range(5)는 0, 1, 2, 3, 4
for i in range(5):
    print("i = ", i)

print("---")

# 1부터 10까지 더하기
total = 0
for n in range(1, 11):
    total = total + n
print("1~10 합계: ", total)

print("---")

# 문자열도 한 글자씩 돌 수 있다
for ch in "AI!":
    print(ch)