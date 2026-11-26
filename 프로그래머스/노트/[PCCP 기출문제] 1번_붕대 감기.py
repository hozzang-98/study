# 프로그래머스 — [PCCP 기출문제] 1번_붕대 감기


from collections import deque

def solution(bandage, health, attacks):
    t, x, y = bandage                  # 붕대 정보 분해: t초 연속 → x씩 회복, 성공 시 y 추가 회복
    max_health = health               # 최대 체력 저장
    attacks = deque(attacks)         # 공격 리스트를 큐로 변환 (앞에서 pop() 하기 위함)
    time = 1                          # 현재 시간 (1초부터 시작)
    success = 0                       # 붕대 연속 성공 시간

    while attacks:
        if attacks[0][0] == time:     # 🔥 현재 시점에 공격이 있으면
            damage = attacks.popleft()[1]   # 피해량 pop
            health -= damage                 # 체력 감소
            success = 0                      # 붕대 연속 성공 초기화
            if health <= 0:                  # 🪦 체력 0 이하 → 죽음
                return -1
        else:                          # ✅ 공격이 없는 경우 → 붕대 감기 진행
            health = min(max_health, health + x)   # 1초당 x만큼 회복
            success += 1                       # 성공 카운트 +1

            if success == t:                   # t초 연속 성공 시
                health = min(max_health, health + y)  # 추가 회복
                success = 0                         # 연속 초기화

        time += 1     # 시간 1초 증가

    return health     # 🎯 모든 공격 후 남은 체력 리턴
