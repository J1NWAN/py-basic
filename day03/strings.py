# 문자열 만들기: 큰따옴표, 작은따옴표 둘 다 가능
a = "안녕하세요"
b = '파이썬'
print(a, b)

# 따옴표 안에 따옴표 넣기
print("그가 말했다: '좋아요'")
print('She said "OK"')

# 특수 문자(이스케이프): \n 줄바꿈, \t 탭
print("첫째 줄 \n둘째 줄")
print("이름\t나이")

# 여러 줄 문자열: 따옴표 3 개
memo = """1. 터미널 열기
2.uv run 하기"""
print(memo)

# 길이, 이어 붙이기, 반복
print(len(a))
print(a + " " + b)
print("-" * 20)