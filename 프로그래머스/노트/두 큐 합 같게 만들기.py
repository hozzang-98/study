# 프로그래머스 — 두 큐 합 같게 만들기


# 길이가 같은 두 개의 큐가 주어집니다. 하나의 큐를 골라 원소를 추출(pop)하고, 추출된 원소를 다른 큐에 집어넣는(insert) 작업을 통해 각 큐의 원소 합이 같도록 만들려고 합니다.
# 
# 이때 필요한 작업의 최소 횟수를 구하고자 합니다. 한 번의 pop과 한 번의 insert를 합쳐서 작업을 1회 수행한 것으로 간주합니다.

# queue1 = [3, 2, 7, 2]
# 
# queue2 = [4, 6, 5, 1]
# 
# 1. queue2의 4, 6, 5를 순서대로 추출하여 queue1에 추가한 뒤, queue1의 3, 2, 7, 2를 순서대로 추출하여 queue2에 추가합니다. 
# 2. 그 결과 queue1은 [4, 6, 5], queue2는 [1, 3, 2, 7, 2]가 되며, 각 큐의 원소 합은 15로 같습니다. 
# 3. 이 방법은 작업을 7번 수행합니다.
# 
# 1. queue1에서 3을 추출하여 queue2에 추가합니다. 그리고 queue2에서 4를 추출하여 queue1에 추가합니다. 
# 2. 그 결과 queue1은 [2, 7, 2, 4], queue2는 [6, 5, 1, 3]가 되며, 각 큐의 원소 합은 15로 같습니다. 
# 3. 이 방법은 작업을 2번만 수행하며, 이보다 적은 횟수로 목표를 달성할 수 없습니다.

queue1 = [3, 2, 7, 2]

queue2 = [4, 6, 5, 1]

def solution(queue1, queue2):

    from collections import deque

    answer = 0

    queue1 = deque(queue1)
    queue2 = deque(queue2)

    limit = len(queue1) * 4

    sum_q1 = sum(queue1)
    sum_q2 = sum(queue2)

    total = sum_q1 + sum_q2

    if total % 2:
        return -1

    while True:

        if sum_q1 > sum_q2:

            tmp = queue1.popleft()
            queue2.append(tmp)

            sum_q1 -= tmp
            sum_q2 += tmp

            answer += 1

        elif sum_q1 < sum_q2:

            tmp = queue2.popleft()
            queue1.append(tmp)

            sum_q1 += tmp
            sum_q2 -= tmp

            answer += 1

        else: # sum_q1 == sum_q2

            break
            
        if answer >= limit:
            
            answer = - 1
            break

    return answer

solution(queue1, queue2)
