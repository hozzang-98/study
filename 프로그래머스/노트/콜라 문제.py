# 프로그래머스 — 콜라 문제


def solution(a, b, n):
    total_cola = 0
    
    while n >= a:
        exchanged = (n // a) * b
        total_cola += exchanged
        n = exchanged + (n % a)

    return total_cola
