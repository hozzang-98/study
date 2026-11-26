# 프로그래머스 — 네트워크


from collections import deque

def solution(n, computers):

    visited = [0] * n
    answer = 0

    def bfs(start):

        queue = deque([start])

        while queue:

            node = queue.popleft() # BFS

            for neighbor in range(n):

                if computers[node][neighbor] == 1 and not visited[neighbor]:

                    visited[neighbor] = 1
                    queue.append(neighbor)

    for i in range(n):

        if not visited[i]:  # 방문하지 않은 노드라면 새로운 네트워크 시작

            visited[i] = 1
            bfs(i)
            answer += 1

    return answer
