# 프로그래머스 — 컨트롤제트


def solution(s):
    answer = 0
    temp = s.split(' ')
    for i in range(len(temp)):
        if temp[i] != 'Z':
            answer += int(temp[i])
        else:
            answer -= int(temp[i-1])
    return answer
