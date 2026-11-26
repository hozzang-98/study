# 프로그래머스 — 야근지수


# 회사원 Demi는 가끔은 야근을 하는데요, 야근을 하면 야근 피로도가 쌓입니다. 
# 
# 야근 피로도는 야근을 시작한 시점에서 남은 일의 작업량을 제곱하여 더한 값입니다. 
# 
# Demi는 N시간 동안 야근 피로도를 최소화하도록 일할 겁니다.
# 
# Demi가 1시간 동안 작업량 1만큼을 처리할 수 있다고 할 때, 퇴근까지 남은 N 시간과 각 일에 대한 작업량 works에 대해 야근 피로도를 최소화한 값을 리턴하는 함수 solution을 완성해주세요.

# 입출력 예 #1
# 
# n=4 일 때, 남은 일의 작업량이 [4, 3, 3] 이라면 야근 지수를 최소화하기 위해 4시간동안 일을 한 결과는 [2, 2, 2]입니다. 이 때 야근 지수는 22 + 22 + 22 = 12 입니다.
# 
# 입출력 예 #2
# 
# n=1일 때, 남은 일의 작업량이 [2,1,2]라면 야근 지수를 최소화하기 위해 1시간동안 일을 한 결과는 [1,1,2]입니다. 야근지수는 12 + 12 + 22 = 6입니다.
# 
# 입출력 예 #3
# 
# 남은 작업량이 없으므로 피로도는 0입니다.

import heapq

n = 4
works = [4,3,3]

def solution(n, works):

    # 모든 작업을 처리할 수 있는 경우
    if sum(works) <= n: return 0
    
    # heapq는 최소힙이므로 최대힙으로 활용하기 위해 음수로 만듬
    works = [-work for work in works]
    heapq.heapify(works)
    
    for _ in range(n):
        
        work = heapq.heappop(works) + 1 # 최댓값 꺼내서 작업 1 처리
        heapq.heappush(works, work)
    
    answer = sum([work ** 2 for work in works])
    
    return answer

solution(n, works)
