# 프로그래머스 — 대충 만든 자판


def solution(keymap, targets):
    # 1. 문자마다 최소 누름 수를 저장할 딕셔너리 생성
    press = {}

    for key in keymap:
        for idx, char in enumerate(key):
            # 더 적은 누름 수로 업데이트
            if char not in press or press[char] > idx + 1:
                press[char] = idx + 1

    # 2. 각 target마다 총 누름 수 계산
    answer = []
    for word in targets:
        total = 0
        for char in word:
            if char in press:
                total += press[char]
            else:
                total = -1
                break
        answer.append(total)

    return answer
