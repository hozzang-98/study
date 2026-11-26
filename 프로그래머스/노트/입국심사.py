# 프로그래머스 — 입국심사


def solution(n, times):

    left, right = 1, max(times) * n  # 최소 시간, 최대 시간
    
    while left <= right:
        
        mid = (left + right) // 2
        processed = sum(mid // time for time in times)  # 현재 시간 동안 심사한 총 인원
        
        if processed >= n:  
            right = mid - 1  # 최소 시간 줄이기
        else:
            left = mid + 1  # 최소 시간 늘리기

    return left  # 최소 시간이 정답
