# input()은 사용자가 입력한 내용을 '문자열'로 돌려준다
birth_year = input("태어난 해를 입력하세요: ")
age = 2026 - int(birth_year) + 1
print("올해 나이(한국식):", age)