# 프로그래머스 — 푸드 파이트 대회


def solution(food):
    left = ''.join(str(i) * (food[i] // 2) for i in range(1, len(food)))
    return left + '0' + left[::-1]
