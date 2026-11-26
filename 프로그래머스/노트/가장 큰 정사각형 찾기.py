# 프로그래머스 — 가장 큰 정사각형 찾기


# 1와 0로 채워진 표(board)가 있습니다. 
# 
# 표 1칸은 1 x 1 의 정사각형으로 이루어져 있습니다. 
# 
# 표에서 1로 이루어진 가장 큰 정사각형을 찾아 넓이를 return 하는 solution 함수를 완성해 주세요. 
# 
# (단, 정사각형이란 축에 평행한 정사각형을 말합니다.)

board = [[0,1,1,1],
         [1,1,1,1],
         [1,1,1,1],
         [0,0,1,0]]

def solution(board):

    answer = board[0][0]

    n = len(board)
    m = len(board[0])

    for i in range(1,n):

        for j in range(1,m):

            if board[i][j] == 1:

                # (i,j) 위치에서 좌상단, 상단, 좌측 모두 1 이상이어야 정사각형 확장 가능하며
                # 이 세 값 중 가장 작은 숫자에 1을 더한 것이 최대 정사각형 한 변의 길이
                board[i][j] = 1 + min(board[i-1][j-1], board[i-1][j], board[i][j-1])

                answer = max(answer, board[i][j])

    return answer ** 2

solution(board)

[[0, 1, 1, 1], 
 [1, 1, 2, 2], 
 [2, 2, 2, 3], 
 [0, 0, 1, 0]]

board
