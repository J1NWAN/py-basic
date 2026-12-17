scores = [72, 95, 88, 60, 95]

print(sum(scores), max(scores), min(scores))
print("평균:", sum(scores) / len(scores))

print(sorted(scores)) # 정렬된 '새 리스트'
print(sorted(scores, reverse=True)) # 큰 것 부터
print(scores) # 원본은 그대로

scores.sort() ## 원본 자체를 정렬
print(scores)
print(scores.count(95)) # 95가 몇 개?