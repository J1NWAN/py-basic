# 변수 만들기: 이름 = 값
name = "지민"
age = 31
height = 172.5
is_developer = True

print(name)
print(age)
print(name, age, height, is_developer)

# type()은 값의 종류(자료형)를 알려 준다
print(type(name))
print(type(age))
print(type(height))
print(type(is_developer))

# 같은 변수에 다른 값을 다시 넣을 수 있다
age = age + 1
print("내년 나이:", age)