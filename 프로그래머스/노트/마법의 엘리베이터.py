# 프로그래머스 — 마법의 엘리베이터


storey = 555

# +- 10의 0,1,2,3.. 제곱 값만큼 층 이동 가능
# 마법의 돌을 최소한으로 쓰고 storey 층에서 0층으로 가는 방법
# 1.만약 현재 자릿값이 6 ~ 9 에 해당한다면 10 에 도달하는 방향으로 마법의 돌을 사용한다.
# 2.만약 현재 자릿값이 0 ~ 4 에 해당한다면 0 에 도달하는 방향으로 마법의 돌을 사용한다.
# 3.만약 현재 자릿값이 5 에 해당한다면 다음 자릿값에 따라 이동하는 방향을 정할 수 있다.
# 3-1. 만약 다음 자릿값이 5 ~ 9에 해당한다면 현재 자릿값을 10 에 도달하는 방향으로 마법의 돌을 사용한다.
# 3-2. 만약 다음 자릿값이 0 ~ 4에 해당한다면 현재 자릿값을 0 에 도달하는 방향으로 마법의 돌을 사용한다.

def solution(storey):

    magic_stone = 0

    while storey:

        mod = storey % 10 

        if mod >= 6 or (mod == 5 and storey//10%10 >= 5):  # 1, 3-1

            count = 10 - mod 
            
            magic_stone += count
            storey += count

        else: # 2, 3-2

            count = mod

            magic_stone += count
            storey -= count

        storey //= 10

    return magic_stone

solution(storey)
