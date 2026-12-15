answer = 37
tries = 0

while True:
    guess = int(input("1~100 사이 숫자:"))
    tries = tries + 1
    if guess > answer:
        print("더 작아요")
    elif guess < answer:
        print("더 커요")
    else:
        print(f"정답! {tries}번 만에 맞혔어요.")
        break