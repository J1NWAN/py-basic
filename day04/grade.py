score = int(input("점수(0~100): "))

if score >= 90:
    grade = "A"
elif score >= 80:
    grade ="B"
elif score >= 70:
    grade = "C"
else:
    grade = "F"

print(f"{score}점은 {grade}등급입니다.")

if score >= 70 and score < 80:
    print("조금만 더 하면 B!")
if score == 100:
    print("만점입니다!")
print("끝")