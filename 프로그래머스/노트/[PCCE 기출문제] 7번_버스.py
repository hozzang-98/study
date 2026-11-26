# 프로그래머스 — [PCCE 기출문제] 7번_버스


def check(num):
    if 0 > num:
        return 0
    else:
        return num

def get_off(station):

    num = 0
    for people in station:
        if people == "Off":
            num += 1

    return num

def get_on(station):

    num = 0
    for people in station:
        if people == "On":
            num += 1

    return num


def solution(seat, passengers):
    
    num_passenger = 0
    for station in passengers:
        num_passenger += get_on(station)
        num_passenger -= get_off(station)
    answer = check(seat - num_passenger)

    return answer
