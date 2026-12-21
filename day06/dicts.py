# ==============================================================
# Day 6 | dicts.py — 딕셔너리: 키로 값 꺼내기/바꾸기/추가, get, in, del, items()
# 실행 방법 : uv run day06/dicts.py
# 실행 결과 :
#   {'name': '지민', 'age': 31, 'lang': 'Java'}
#   지민
#   {'name': '지민', 'age': 32, 'lang': 'Java', 'city': '대전'}
#   None
#   (없음)
#   True
#   3 {'name': '지민', 'age': 32, 'city': '대전'}
#   name -> 지민
#   age -> 32
#   city -> 대전
# ==============================================================

# 딕셔너리: {키 : 값, ...} 이름(키)으로 값을 찾는 상자
# 키 3개(name, age, lang)를 가진 딕셔너리 (출력 없음)
user = {"name":"지민", "age":31, "lang":"Java"}
# 전체 출력 → 출력: {'name': '지민', 'age': 31, 'lang': 'Java'}
print(user)
# 대괄호에 키를 넣어 값을 꺼낸다 → 출력: 지민
print(user["name"])  # 키로 값 꺼내기

# 이미 있는 키 "age" → 값을 32로 덮어쓴다
user["age"] = 32  # 있는 키 > 값 바꾸기
# 없는 키 "city" → 새 항목으로 맨 뒤에 추가된다
user["city"] = "대전"  # 없는 키 > 새로 추가
# → 출력: {'name': '지민', 'age': 32, 'lang': 'Java', 'city': '대전'}
print(user)

# get(): 없는 키여도 에러(KeyError) 대신 None → 출력: None
print(user.get("email"))  # 없으면 None
# get(키, 기본값): 없으면 기본값을 돌려준다 → 출력: (없음)
print(user.get("email", "(없음)"))  # 없으면 기본값
# in: 키가 들어 있나? (값이 아니라 키를 검사) → 출력: True
print("lang" in user)  # 키가 있나?

# del: "lang" 키와 그 값을 삭제
del user["lang"]  # 지우기
# 남은 항목 수와 딕셔너리 → 출력: 3 {'name': '지민', 'age': 32, 'city': '대전'}
print(len(user), user)

# items(): (키, 값) 쌍을 돌려주어 두 변수로 언패킹하며 반복
for key, value in user.items():  # 키와 값을 짝으로
    # → 출력: name -> 지민 / age -> 32 / city -> 대전
    print(f"{key} -> {value}")
