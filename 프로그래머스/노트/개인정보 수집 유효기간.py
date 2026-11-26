# 프로그래머스 — 개인정보 수집 유효기간


# 고객의 약관 동의를 얻어서 수집된 1~n번으로 분류되는 개인정보 n개가 있습니다. 
# 
# 약관 종류는 여러 가지 있으며 각 약관마다 개인정보 보관 유효기간이 정해져 있습니다. 당신은 각 개인정보가 어떤 약관으로 수집됐는지 알고 있습니다. 
# 
# 수집된 개인정보는 유효기간 전까지만 보관 가능하며, 유효기간이 지났다면 반드시 파기해야 합니다.
# 
# 예를 들어, A라는 약관의 유효기간이 12 달이고, 2021년 1월 5일에 수집된 개인정보가 A약관으로 수집되었다면 해당 개인정보는 2022년 1월 4일까지 보관 가능하며 2022년 1월 5일부터 파기해야 할 개인정보입니다.

today = "2022.05.19"

# 약관 종류
terms = ["A 6", "B 12", "C 3"]

# 정보 수집 일자
privacies = ["2021.05.02 A", "2021.07.01 B", "2022.02.19 C", "2022.02.20 C"]

def date_to_day(x):

    year, month, day = x.split('.')

    return int(year) * 12 * 28 + int(month) * 28 + int(day)

def solution(today, terms, privacies):
    
    answer = []

    term_dic = {term.split()[0]: int(term.split()[1])*28 for term in terms}

    for idx, privacy in enumerate(privacies):

        date, type = privacy.split()

        limit = date_to_day(date) + term_dic[type]

        if date_to_day(today) < limit: # 아직 안지났으면

            continue

        else:

            answer.append(idx+1)
        
    return answer

solution(today, terms, privacies)

from datetime import datetime

def date_to_day(x):

    year, month, day = x.split('.')

    return int(year) * 12 * 28 + int(month) * 28 + int(day)

date_to_day("2021.05.02")
