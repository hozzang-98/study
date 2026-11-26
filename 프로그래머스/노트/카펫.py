# 프로그래머스 — 카펫


def solution(brown, yellow):
    
    total = brown + yellow
    
    for height in range(1, int(total ** 0.5) + 1):  
    
        if total % height == 0:  
            width = total // height  
            
            if 2 * (width + height - 2) == brown:  
                
                return [width, height]
