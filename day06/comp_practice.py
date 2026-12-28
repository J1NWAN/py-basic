with open("day04/app.log", encoding="utf-8") as f:
    rows = [line.strip().split(" ", 4) for line in f]

error_services = {row[3] for row in rows if row[2] == "ERROR"}
print("에러가 난 서비스:", sorted(error_services))

warn_by_time = {row[1]: row[4] for row in rows if row[2] == "WARN"}
print("경고:", warn_by_time)