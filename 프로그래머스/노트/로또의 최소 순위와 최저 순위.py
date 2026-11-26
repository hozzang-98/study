# 프로그래머스 — 로또의 최소 순위와 최저 순위


def solution(lottos, win_nums):
    matched = len(set(lottos) & set(win_nums))  # 맞춘 숫자 개수
    cnt_0 = lottos.count(0)                     # 0의 개수

    rank = [6,6,5,4,3,2,1]  # index: 맞춘 수 → value: 등수

    return [rank[matched + cnt_0], rank[matched]]
