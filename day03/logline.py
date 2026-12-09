line = "2026-12-08 09:15:02 ERROR payment 결제 시간 초과"

parts = line.split(" ", 4) # 공백 기준으로 최대 4번 자르기
print(parts)

date = parts[0]
time = parts[1]
level = parts[2]
service = parts[3]
message = parts[4]

print(f"날짜: {date}")
print(f"시각: {time[:2]}시")
print(f"레벨: {level}")
print(f"서비스: {service}")
print(f"메세지: {message}")