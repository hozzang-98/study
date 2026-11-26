# 프로그래머스 — n진수게임


# 튜브가 활동하는 코딩 동아리에서는 전통적으로 해오는 게임이 있다. 이 게임은 여러 사람이 둥글게 앉아서 숫자를 하나씩 차례대로 말하는 게임인데, 규칙은 다음과 같다.
# 숫자를 0부터 시작해서 차례대로 말한다. 첫 번째 사람은 0, 두 번째 사람은 1, … 열 번째 사람은 9를 말한다.
# 10 이상의 숫자부터는 한 자리씩 끊어서 말한다. 즉 열한 번째 사람은 10의 첫 자리인 1, 열두 번째 사람은 둘째 자리인 0을 말한다.

# 진법 n, 미리 구할 숫자의 갯수 t, 게임에 참가하는 인원 m, 튜브의 순서 p 가 주어진다.

# 튜브가 말해야 하는 숫자 t개를 공백 없이 차례대로 나타낸 문자열. 단, 10~15는 각각 대문자 A~F로 출력한다.

def n_convert(number, n):

    if number == 0:
        return '0'
    
    NUMBERS = "0123456789ABCDEF"
    res = ""
    while number > 0:
        number, mod = divmod(number, n)
        res += NUMBERS[mod]

    return res[::-1]

    
n_convert(10,2)

n = 2 # 진법
t = 4 # 미리 구할 숫자의 개수
m = 2 # 게임 참가 인원
p = 1 # 튜브 순서

# N진수 변환 함수
def n_convert(number, n):

    if number == 0:
        return '0'
    
    NUMBERS = "0123456789ABCDEF"
    res = ""
    while number > 0:
        number, mod = divmod(number, n)
        res += NUMBERS[mod]

    return res[::-1]

def solution(n, t, m, p):

    answer = ''
    total = ''
    tube_turn = p-1

    for num in range(t*m):

        total += n_convert(num,n) # 전체 숫자를 모두 구해놓음

    while True:

        if len(answer) == t: # 튜브가 말할 숫자의 개수가 다 채워지면 While문 종료

            break

        answer += total[tube_turn] # 그 중에서 튜브가 하는 인덱스들만 선별
        tube_turn += m 

    return answer

solution(n, t, m, p)

divmod(5,2) # 몫, 나머지
