# 프로그래머스 — 타겟 넘버


def solution(numbers, target):

    def dfs(idx, current_sum):
        # 모든 숫자를 사용한 경우
        if idx == len(numbers):
            return 1 if current_sum == target else 0
        
        # 다음 숫자를 더하거나 빼는 두 가지 경우 탐색
        return dfs(idx + 1, current_sum + numbers[idx]) + dfs(idx + 1, current_sum - numbers[idx])
    
    return dfs(0, 0)
