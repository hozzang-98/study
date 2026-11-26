# 프로그래머스 — 불량 사용자


from itertools import product

def is_match(user, banned):
    if len(user) != len(banned):
        return False
    for u, b in zip(user, banned):
        if b != '*' and u != b:
            return False
    return True

def solution(user_id, banned_id):
    from itertools import product

    # 1️⃣ 각 banned_id에 매칭될 수 있는 user_id 리스트 생성
    matches = []
    for b_id in banned_id:
        possible_users = [u_id for u_id in user_id if is_match(u_id, b_id)]
        matches.append(possible_users)

    # 2️⃣ 모든 가능한 조합을 만들어 중복을 제거 (set 사용)
    result = set()
    for candidate in product(*matches):  # 가능한 조합 생성
        if len(set(candidate)) == len(banned_id):  # 중복 제거 후 길이 일치하는 경우만 저장
            result.add(tuple(sorted(candidate)))  # 순서가 다를 경우 동일한 경우로 처리

    return len(result)
