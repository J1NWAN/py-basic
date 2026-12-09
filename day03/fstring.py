name = "지민"
age = 31
height = 172.456
price = 1234567

# f-string: 따옴표 앞에 f, 중괄호 { } 안에 변수나 계산
print(f"{name}님은 {age}살 입니다.")
print(f"내년에는 {age + 1}살이 됩니다.")

# 중괄호 안에서 : 뒤에 모양(형식)을 지정
print(f"키: {height:.1f}cm") # 소수 첫째 자리까지
print(f"가격: {price:,}원") # 세 자리마다 쉼표
print(f"[{name:>6}]") # 6칸 오른쪽 정렬
print(f"[{name:<6}]") # 6칸 왼쪽 정렬
print(f"[{age:03d}]") # 3자리, 빈 자리는 0