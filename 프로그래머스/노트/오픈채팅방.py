# 프로그래머스 — 오픈채팅방


def solution(record):

    answer = []

    # 아이디: 닉네임 Dictionary 
    dic = {}

    for rec in record:

        if 'Enter' in rec or 'Change' in rec:

            dic[rec.split()[1]] = rec.split()[2]

    for rec in record:

        if 'Enter' in rec:

            answer.append("{}님이 들어왔습니다.".format(dic[rec.split()[1]]))

        elif 'Leave' in rec:

            answer.append("{}님이 나갔습니다.".format(dic[rec.split()[1]]))

    return answer
