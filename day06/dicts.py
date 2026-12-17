# 딕셔너리: {키 : 값, ...} 이름(키)으로 값을 찾는 상자
user = {"name":"지민", "age":31, "lang":"Java"}
print(user)
print(user["name"]) # 키로 값 꺼내기

user["age"] = 32 # 있는 키 > 값 바꾸기
user["city"] = "대전" # 없는 키 > 새로 추가
print(user)

print(user.get("email")) # 없으면 None
print(user.get("email", "(없음)")) # 없으면 기본값
print("lang" in user) # 키가 있나?

del user["lang"] # 지우기
print(len(user), user)

for key, value in user.items(): # 키와 값을 짝으로
    print(f"{key} -> {value}")