line = "2026-12-08 14:03:41 WARN auth 비밀번호 5회 실패"

parts = line.split(" ", 4) # 공백 기준으로 최대 4번 자르기
print(parts)

date = parts[0]
time = parts[1]
level = parts[2]
service = parts[3]
message = parts[4]

print(f"[{level}] {time[:5]} {service}: {message}")