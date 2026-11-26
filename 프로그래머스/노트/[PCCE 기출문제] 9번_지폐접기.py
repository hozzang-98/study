# 프로그래머스 — [PCCE 기출문제] 9번_지폐접기


def solution(wallet, bill):
    answer = 0
    w_min, w_max = sorted(wallet)
    b_min, b_max = sorted(bill)

    while b_min > w_min or b_max > w_max:
        # 긴 쪽을 반으로 접기
        if b_max >= b_min:
            b_max //= 2
        else:
            b_min //= 2

        answer += 1

        # 다시 정렬된 상태 유지
        b_min, b_max = sorted([b_min, b_max])

    return answer
