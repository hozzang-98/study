# 프로그래머스 — 실패율


# 실패율은 다음과 같이 정의한다.
# * 스테이지에 도달했으나 아직 클리어하지 못한 플레이어의 수 / 스테이지에 도달한 플레이어 수

# 전체 스테이지의 개수 N, 게임을 이용하는 사용자가 현재 멈춰있는 스테이지의 번호가 담긴 배열 stages가 매개변수로 주어질 때, 실패율이 높은 스테이지부터 내림차순으로 스테이지의 번호가 담겨있는 배열을 return 하도록 solution 함수를 완성하라.

N = 5
stages = [2, 1, 2, 6, 2, 4, 3, 3]

def solution(N, stages):

    players_at_stage = [0] * (N + 1)  # N+1은 마지막 스테이지 클리어 이후 사람들

    for stage in stages:
        players_at_stage[stage-1] += 1 # 단계별 정체한 사람

    total_players = len(stages)  # 총 유저 수

    stage_dict = {}

    for i in range(1,N+1):

        if total_players == 0:

            failure = 0

        else:

            failure = players_at_stage[i-1] / total_players

        stage_dict[i] = failure
        total_players -= players_at_stage[i-1] # 앞 스테이지에서 걸린 사람은 다음 스테이지 실패율에 관여하지 않으므로 

    stage_dict = sorted(stage_dict.items(), key = lambda x:(-x[1], x[0])) # 정렬 기준: 실패율 내림차순, 스테이지 오름차순
  
    answer = [stage[0] for stage in stage_dict]

    return answer

solution(N, stages)
