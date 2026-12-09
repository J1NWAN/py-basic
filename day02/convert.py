# 문자열 "30"과 숫자 30은 다르다
text = "30"
number = 30

print(text + text) # 문자열끼리 + 는 이어 붙이기
print(number + number) # 숫자끼리 + 는 더하기

# 자료형 바꾸기
print(int(text) + 1) # 문자열 -> 정수
print(str(number) + "살") # 정수 -> 문자열
print(float("3.5") * 2) # 문자열 -> 소수