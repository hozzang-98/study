# 프로그래머스 — 잘라서배열로저장하기


def solution(my_str, n):
    
    answer = []
    
    v = len(my_str) // n
    mod = len(my_str) % n
    
    
    for i in range(v):
        answer.append(my_str[i*n:(i+1)*n])
    
    if mod != 0: # n의 배수가 아니어서 나머지 문자열이 있다면
        answer.append(my_str[v*n:])

    return answer
