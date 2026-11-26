# 프로그래머스 — 롤케이크 자르기


topping = [1, 2, 1, 3, 1, 4, 1, 2]

def solution(topping):

    answer = 0

    from collections import Counter

    top_dic = Counter(topping)
    bro_dic = set()
    for i in topping:

        top_dic[i] -= 1
        bro_dic.add(i)

        if top_dic[i] == 0:
            top_dic.pop(i)    

        if len(top_dic) == len(bro_dic):

            answer += 1

    return answer

solution(topping)
