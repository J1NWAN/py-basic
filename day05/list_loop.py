# ==============================================================
# Day 5 | list_loop.py — 리스트 반복: for, enumerate(번호), zip(나란히), 조건으로 모으기
# 실행 방법 : uv run day05/list_loop.py
# 실행 결과 :
#   KIM
#   LEE
#   PARK
#   0 kim
#   1 lee
#   2 park
#   kim: 31살
#   lee: 28살
#   park: 35살
#   ['kim', 'park']
# ==============================================================

# 이름 3개가 든 리스트 (출력 없음)
names = ["kim", "lee", "park"]
# 같은 순서로 나이 3개가 든 리스트 (출력 없음)
ages = [31, 28, 35]

# 하나씩 꺼내기
# names 의 항목을 name 에 차례로 넣으며 반복
for name in names:
    # 대문자로 바꿔 출력 → 출력: KIM / LEE / PARK
    print(name.upper())

# 번호와 함께: enumerate
# enumerate 는 (번호, 값) 쌍을 돌려준다 — 번호는 0부터 시작
for i, name in enumerate(names):
    # → 출력: 0 kim / 1 lee / 2 park
    print(i, name)

# 두 리스트를 나란히: zip
# zip 은 두 리스트에서 같은 자리끼리 짝을 지어 준다: ("kim", 31), ("lee", 28), ("park", 35)
for name, age in zip(names, ages):
    # → 출력: kim: 31살 / lee: 28살 / park: 35살
    print(f"{name}: {age}살")

# 빈 리스트에 조건에 맞는 것만 모으기
# 결과를 담을 빈 리스트 (출력 없음)
adults_over_30 = []
# 다시 이름과 나이를 짝지어 반복
for name, age in zip(names, ages):
    # 30살 이상이면 (kim 31, park 35 해당 / lee 28 제외)
    if age >= 30:
        # append()로 리스트 맨 뒤에 이름 추가
        adults_over_30.append(name)
# 모인 결과 출력 → 출력: ['kim', 'park']
print(adults_over_30)
