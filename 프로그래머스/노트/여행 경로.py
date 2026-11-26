# 프로그래머스 — 여행 경로


def solution(tickets):

    from collections import defaultdict

    airport_graph = defaultdict(list) # 공항별로 여러 도착지가 있을 수 있으므로 Value의 자료 구조가 List 형식인 Dictionary 사용

    for start, end in tickets: # 공항별 도착지 정보 추가

        airport_graph[start].append(end)

    answer = []

    # 후입 선출 Stack, ICN 출발지 고정
    stack = ['ICN']

    for key in airport_graph.keys():

        airport_graph[key].sort(reverse=True) # 알파벳 순서로 먼저 경유하고 Stack을 활용하므로 역정렬

    while stack:

        node = stack.pop()

        if airport_graph[node]: # 아직 갈 경유지가 남았다면

            stack.append(node) # 출발지
            stack.append(airport_graph[node].pop()) # 목적지

        else: # 더 이상 갈 경유지가 없다면 경로 추가
            
            answer.append(node)


    return answer[::-1] # 역순이므로 반대로 반환
