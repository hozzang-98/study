# 프로그래머스 — 옹알이 (1)


import re

def solution(babbling):

    pattern = re.compile(r'^(aya|ye|woo|ma)+$')  # 정규표현식 패턴 정의
    
    return sum(1 for b in babbling if pattern.fullmatch(b))
