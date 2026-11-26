# 프로그래머스 — 가장 큰 수


def solution(numbers):
    
    answer = ''

    numbers = list(map(str, numbers)) 

    numbers.sort(key = lambda x: x*3, reverse=True)

    answer = str(int(''.join(numbers)))
    
    return answer
