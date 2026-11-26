# 프로그래머스 — 튜플


# 셀수있는 수량의 순서있는 열거 또는 어떤 순서를 따르는 요소들의 모음을 튜플(tuple)이라고 합니다. n개의 요소를 가진 튜플을 n-튜플(n-tuple)이라고 하며, 다음과 같이 표현할 수 있습니다.

# 특정 튜플을 표현하는 집합이 담긴 문자열 s가 매개변수로 주어질 때, s가 표현하는 튜플을 배열에 담아 return 하도록 solution 함수를 완성해주세요.

s = "{{4,2,3},{3},{2,3,4,1},{2,3}}"

def solution(s):

    import re

    from collections import Counter

    cnt_dic = Counter(re.findall(r'\d+', s)).most_common() # most_common: 빈도수 기준 내림차순

    return [int(k) for k, v in cnt_dic]


solution(s)
