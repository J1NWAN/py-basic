text = "  Hello, Python World  "

print(text.strip()) # 앞뒤 공백 제거
print(text.lower()) # 모두 소문자
print(text.upper()) # 모두 대문자
print(text.replace("World", "세계"))
print(text.strip().startswith("Hello"))
print("Python" in text) # 포함되어 있나?
print(text.count("o")) # "o"가 몇 번?

csv = "사과,배,포도"
print(csv.split(",")) # 쉼표로 자르기 -> 리스트
print(" / ".join(["사과", "배", "포도"])) # 리스트를 이어 붙이기