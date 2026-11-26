# 프로그래머스 — 올바른 괄호


def solution(s):

    stack = []  # 스택

    for c in s:

        if c == '(':
            stack.append(c)  # 여는 괄호는 스택에 추가

        elif c == ')':
            if not stack:  # 스택이 비어 있으면 짝이 맞지 않음
                return False
            stack.pop()  # 짝을 맞춰서 여는 괄호 제거

    return len(stack) == 0  # 스택이 비어 있으면 모든 괄호가 짝이 맞음
