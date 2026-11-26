# 프로그래머스 — 단어 변환


from collections import deque

def can_transform(word1, word2):
    """ 두 단어가 한 글자 차이인지 판별 """
    return sum([w1 != w2 for w1, w2 in zip(word1, word2)]) == 1

def solution(begin, target, words):
    if target not in words:  
        return 0  # target이 words에 없으면 변환 불가능

    queue = deque([(begin, 0)])  # (현재 단어, 변환 횟수)
    visited = set()  # 방문한 단어 집합

    while queue:
        word, cnt = queue.popleft()
        if word == target:
            return cnt  # 최소 변환 횟수 반환

        for next_word in words:
            if next_word not in visited and can_transform(word, next_word):
                queue.append((next_word, cnt + 1))
                visited.add(next_word)  # 방문 처리

    return 0  # 변환 불가능한 경우
