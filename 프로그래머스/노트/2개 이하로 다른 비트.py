# 프로그래머스 — 2개 이하로 다른 비트


numbers = [2,7]

def solution(numbers):
    
    answer = []
    
    for number in numbers:
        
        bin_num = list('0'+bin(number)[2:]) # 2진수로 만들어주고 편의를 위해 앞에 0을 붙임
        idx = ''.join(bin_num).rfind('0') # 가장 뒤에 있는 0의 인덱스를 찾음
        bin_num[idx] = '1' # 그 인덱스를 1로 바꿔줌
        
        if number % 2 == 1: # 홀수면
            
            bin_num[idx+1] = '0' # 다음 인덱스는 0으로 바꿔줌
            
        answer.append(int(''.join(bin_num),2))
        
    return answer

solution(numbers)
