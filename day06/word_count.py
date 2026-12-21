text = "ai is fun and python is fun and ai is the future"

counts = {}
for word in text.split():
    counts[word] = counts.get(word, 0) + 1
print(counts)

best_word = ""
best_count = 0
for word, count in counts.items():
    if count > best_count:
        best_word = word
        best_count = count
print(f"가장 많이 나온 단어: {best_word} ({best_count}번)")