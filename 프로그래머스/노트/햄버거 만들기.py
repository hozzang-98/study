# 프로그래머스 — 햄버거 만들기


def solution(ingredient):
    answer = 0
    stack = []

    for ing in ingredient:
        stack.append(ing)
        if len(stack) >= 4:
            if stack[-4] == 1 and stack[-3] == 2 and stack[-2] == 3 and stack[-1] == 1:
                answer += 1
                for _ in range(4):
                    stack.pop()
    return answer
