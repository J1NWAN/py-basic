# ==============================================================
# Day 3 | email.py — 실습 과제: 이메일을 입력받아 아이디/도메인 분리하고 아이디 가리기
# 실행 방법 : uv run day03/email.py   (실행하면 키보드 입력을 기다림)
# 실행 예시 ("  jinwan@example.com  " 입력 시) :
#   이메일:  jinwan@example.com
#   아이디: jinwan
#   도메인: example.com
#   가린 아이디: ji****
# ==============================================================

# 입력받은 문자열의 앞뒤 공백을 strip()으로 없애고 저장한다 → 화면: 이메일:  (예: "jinwan@example.com")
email = input("이메일:").strip()
# "@"를 기준으로 잘라 리스트로 만든다 → ["jinwan", "example.com"] (출력 없음)
parts = email.split("@")
# 리스트의 0번째(앞부분)가 아이디 → "jinwan" (출력 없음)
user_id = parts[0]
# 리스트의 1번째(뒷부분)가 도메인 → "example.com" (출력 없음)
domain = parts[1]
# f-string으로 아이디를 출력한다 → 출력: 아이디: jinwan
print(f"아이디: {user_id}")
# f-string으로 도메인을 출력한다 → 출력: 도메인: example.com
print(f"도메인: {domain}")
# 앞 2글자(user_id[:2])는 보여 주고, 나머지 글자 수(len - 2)만큼 "*"를 반복해 붙인다 → 출력: 가린 아이디: ji****
print(f"가린 아이디: {user_id[:2]}{'*' * (len(user_id) - 2)}")
