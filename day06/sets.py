# ==============================================================
# Day 6 | sets.py — 세트(set): 중복 제거, add, 정렬, 교집합(&)/합집합(|)/차집합(-)
# 실행 방법 : uv run day06/sets.py
# 실행 결과 :   ※ 세트는 순서가 없어 {...} 안의 순서는 실행할 때마다 달라질 수 있음
#   {'park', 'lee', 'kim'}
#   3 명
#   ['choi', 'kim', 'lee', 'park']
#   {'lee'}
#   {'choi', 'park', 'lee', 'kim'}
#   {'park', 'kim'}
# ==============================================================

# 세트: {값, ...} 중복 없음, 순서 없음
# 중복(kim 2번, lee 2번)이 섞인 사용자 리스트 (출력 없음)
users = ["kim", "lee", "kim", "park", "lee"]
# set()으로 바꾸면 중복이 사라진다 → {'kim', 'lee', 'park'} (출력 없음)
unique = set(users)
# → 출력 예: {'park', 'lee', 'kim'}  (순서는 매번 다를 수 있음)
print(unique)
# 중복 제거 후 개수 → 출력: 3 명
print(len(unique), "명")

# add(): 새 값 "choi" 추가 → 4개
unique.add("choi")
# 이미 있는 "kim"을 또 넣으면 변화 없음 → 여전히 4개
unique.add("kim")  # 이미 있으면 아무 일도 없음
# sorted()는 세트를 알파벳 순으로 정렬한 리스트로 돌려준다 → 출력: ['choi', 'kim', 'lee', 'park']
print(sorted(unique))  # 정렬해서 리스트로

# 중괄호로 바로 만든 세트: 월요일 접속자 (출력 없음)
monday = {"kim", "lee", "park"}
# 화요일 접속자 (출력 없음)
tuesday = {"lee", "choi"}
# & 교집합: 이틀 모두 접속한 사람 → 출력: {'lee'}
print(monday & tuesday)  # 둘다 (교집합)
# | 합집합: 하루라도 접속한 사람 → 출력 예: {'choi', 'park', 'lee', 'kim'}
print(monday | tuesday)  # 하나라도 (합집합)
# - 차집합: 월요일에만 접속한 사람 → 출력 예: {'park', 'kim'}
print(monday - tuesday)  # 월요일에만 (차집합)
