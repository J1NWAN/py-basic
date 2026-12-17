todos = ["메일 확인", "회의", "코드 리뷰"]

todos.append("배포")
todos.remove("회의")
todos.insert(0, "커피")

for i, todo in enumerate(todos, start=1):
    print(f"{i}. {todo}")
print(f"할 일 {len(todos)}개")