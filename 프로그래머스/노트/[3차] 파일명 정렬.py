# 프로그래머스 — [3차] 파일명 정렬


import re

def solution(files):

    answer = [re.split(r'([0-9]+)',i) for i in files] # 정규 표현식을 활용해 숫자인 걸 기준으로 split해 list 생성

    answer.sort(key=lambda x:(x[0].lower(),int(x[1]))) # head, number 기준 정렬

    answer = [''.join(i) for i in answer] # 다시 Join

    return answer

import re

def solution(files):

    def key_func(file):

        match = re.match(r'([^\d]+)(\d+)(.*)', file)  # HEAD, NUMBER, TAIL 추출
        head, number, tail = match.groups()
        
        return (head.lower(), int(number))  # 정렬 기준 적용

    return sorted(files, key=key_func)
