# 세트: {값, ...} 중복 없음, 순서 없음
users = ["kim", "lee", "kim", "park", "lee"]
unique = set(users)
print(unique)
print(len(unique), "명")

unique.add("choi")
unique.add("kim") # 이미 있으면 아무 일도 없음
print(sorted(unique)) # 정렬해서 리스트로

monday = {"kim", "lee", "park"}
tuesday = {"lee", "choi"}
print(monday & tuesday) # 둘다 (교집합)
print(monday | tuesday) # 하나라도 (합집합)
print(monday - tuesday) # 월요일에만 (차집합)