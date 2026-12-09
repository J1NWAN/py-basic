email = input("이메일:").strip()
parts = email.split("@")
user_id = parts[0]
domain = parts[1]
print(f"아이디: {user_id}")
print(f"도메인: {domain}")
print(f"가린 아이디: {user_id[:2]}{'*' * (len(user_id) - 2)}")
