# 프로그래머스 — 삼각달팽이


def solution(n):
    
    answer = [[0 for i in range(1,j+1)] for j in range(1,n+1)] # 삼각형
    
    x, y = -1, 0
    num = 1
    
    for i in range(n): 
        
        for j in range(i,n):
            
            if i % 3 == 0: # 왼쪽 변이면 아래로
                
                x += 1
                
            elif i % 3 == 1: # 아랫 변이면 오른쪽으로
                
                y += 1
                
            else: # 아니면 왼쪽 위로
                
                x -= 1
                y -= 1
                
            answer[x][y] = num
            num +=1
    
    return sum(answer,[])
