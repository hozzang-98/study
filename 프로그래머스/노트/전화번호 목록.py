# 프로그래머스 — 전화번호 목록


def solution(phone_book):

    hash_map = {number: True for number in phone_book}  # 전화번호 목록을 해시맵(딕셔너리)으로 저장

    for number in phone_book:
        prefix = ""
        for s in number[:-1]:  # 마지막 글자는 제외하고 접두어를 하나씩 만들어 검사
            prefix += s
            if prefix in hash_map:  # 접두어가 해시맵에 존재하면 False 반환
                return False
                
    return True  # 접두어 관계가 없으면 True 반환
