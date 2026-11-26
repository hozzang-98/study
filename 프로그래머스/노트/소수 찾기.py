# 프로그래머스 — 소수 찾기


from itertools import permutations

def solution(numbers):

    def is_prime(n):
    
        if n < 2:
            return False
            
        for i in range(2, int(n ** 0.5) + 1):
        
            if n % i == 0:
                return False
                
        return True

    # 가능한 모든 숫자 조합 생성
    nums = {int(''.join(p)) for i in range(1, len(numbers) + 1) for p in permutations(numbers, i)}

    # 소수 개수 반환
    return sum(1 for num in nums if is_prime(num))
