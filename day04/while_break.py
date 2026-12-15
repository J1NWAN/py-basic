# while: 조건이 참인 동안 반복
count = 3
while count > 0:
    print(f"{count}...")
    count = count - 1
print("발사!")

print("---")

# countinue: 이번 바퀴는 건너뛰기, break: 반복을 끝내기
for n in range(1, 10):
    if n % 2 == 0:
        continue
    if n > 7:
        break
    print("홀수:", n)