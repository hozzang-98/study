# 프로그래머스 — 2016년


def is_prime(n):

    if n == 1:

        return False
    
    elif n == 2 or n == 3:

        return True

    else:

        for i in range(2,int(n**0.5)+1):

            if n % i == 0:

                return False
        
        return True


def solution(n):

    answer = 0
    
    for i in range(1, n+1):

        if is_prime(i):

            answer += 1
    
    return answer

def solution(n):
    
    prime = [True] * (n + 1)
    prime[0] = prime[1] = False

    for i in range(2, int(n ** 0.5) + 1):
        if prime[i]:
            for j in range(i*i, n+1, i):
                prime[j] = False

    return sum(prime)
