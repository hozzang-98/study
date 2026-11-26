# 프로그래머스 — 외계어사전


from itertools import permutations

def solution(spell, dic):

    answer = 2

    sp = ["".join(myset) for myset in list(permutations(spell))]

    for word in sp:

        if word in dic:
            
            answer = 1
    
    return answer
