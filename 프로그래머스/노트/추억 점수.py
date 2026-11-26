# 프로그래머스 — 추억 점수


def solution(name, yearning, photo):
    dic = {n: score for n, score in zip(name, yearning)}
    return [sum(dic.get(person, 0) for person in p) for p in photo]
