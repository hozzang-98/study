# 프로그래머스 — 덧칠하기


import bisect

def solution(n, m, section):
    answer = 0
    i = 0

    while i < len(section):
        answer += 1
        end = section[i] + m - 1
        # end보다 큰 값이 처음 등장하는 인덱스를 찾아서 그걸 i로 설정
        i = bisect.bisect_right(section, end)

    return answer
