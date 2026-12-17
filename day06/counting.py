levels = ["INFO", "INFO", "ERROR", "WARN", "INFO", "ERROR"]

counts = {}
for level in levels:
    print(level, counts.get(level), counts.get(level, 0))
    counts[level] = counts.get(level, 0) + 1
    print(f"{level:<5} 넣은 뒤: {counts}")

print("최종:", counts)