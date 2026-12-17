fruits = ["사과", "배", "포도"]
print(fruits)
print(len(fruits))
print(fruits[0], fruits[-1])

# 추가
fruits.append("귤") # 맨 뒤에 추가
fruits.insert(1, "딸기") # 1번 자리에 끼워 넣기
print(fruits)

# 삭제
fruits.remove("배") # 값으로 지우기 (처음 만난 하나)
last = fruits.pop() # 맨 뒤를 꺼내면서 지우기
print(fruits, "/ 꺼낸 것:", last)

# 바꾸기 (문자열과 달리 리스트는 바꿀 수 있다)
fruits[0] = "청사과"
print(fruits)

# 포함 여부, 자르기
print("포도" in fruits)
print(fruits[:2])