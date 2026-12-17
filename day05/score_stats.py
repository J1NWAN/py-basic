scores = [72, 95, 88, 60, 95, 81, 77]

print(f"평균: {sum(scores) / len(scores):.1f}")
print("최고:", max(scores))
print("최저:", min(scores))

count = 0
for s in scores:
    if s >= 80:
        count = count + 1
print("80점 이상:", count, "명")

top3 = sorted(scores, reverse=True)[:3]
print("상위 3개:", top3)