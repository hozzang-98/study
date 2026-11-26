# 프로그래머스 — 리코챗 로봇


# 리코쳇 로봇이라는 보드게임이 있습니다.
# 
# 이 보드게임은 격자모양 게임판 위에서 말을 움직이는 게임으로, 시작 위치에서 출발한 뒤 목표 위치에 정확하게 멈추기 위해 최소 몇 번의 이동이 필요한지 말하는 게임입니다.
# 
# 이 게임에서 말의 이동은 현재 위치에서 상, 하, 좌, 우 중 한 방향으로 게임판 위의 장애물이나 게임판 가장자리까지 부딪힐 때까지 미끄러져 움직이는 것을 한 번의 이동으로 정의합니다.
# 
# 다음은 보드게임판을 나타낸 예시입니다. ("."은 빈 공간을, "R"은 로봇의 처음 위치를, "D"는 장애물의 위치를, "G"는 목표지점을 나타냅니다.)

board = ["...D..R", ".D.G...", "....D.D", "D....D.", "..D...."]

def solution(board):

    # 방향 리스트
    dx=[-1,1,0,0]
    dy=[0,0,1,-1]

    from collections import deque

    n = len(board) # 행
    m = len(board[0]) # 열

    # 시작점 찾기
    for i in range(n):

        for j in range(m):

            if board[i][j] == "R": 

                S_X = i
                S_Y = j
            
            else: continue

    dq = deque()
    dq.append((S_X, S_Y, 0))

    dist = [[-1 for i in range(m)] for j in range(n)]
    dist[S_X][S_Y] = 0

    while dq:

        x, y, cost = dq.popleft()

        if board[x][y] == "G":

            return cost

        for i in range(4):
            
            n_x = x
            n_y = y

            while (0 <= n_x + dx[i] < n) and (0 <= n_y + dy[i] < m) and (board[n_x + dx[i]][n_y + dy[i]] != "D"):

                n_x += dx[i]
                n_y += dy[i]

            if dist[n_x][n_y] == -1: # 아직 안 간 곳이라면

                dist[n_x][n_y] = cost + 1
                dq.append((n_x,n_y,cost+1))

    return -1

solution(board)
