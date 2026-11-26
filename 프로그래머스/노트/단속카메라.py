# 프로그래머스 — 단속카메라


def solution(routes):
    
    routes.sort(key=lambda x: x[1])  # 진출 지점 기준 정렬
    answer = 1  # 첫 번째 카메라는 첫 번째 차량의 진출 지점에 설치
    camera = routes[0][1]  # 첫 번째 카메라 위치

    for s, e in routes:
        if s > camera:  # 현재 카메라로 단속이 안되는 경우
            answer += 1
            camera = e  # 새로운 카메라 설치

    return answer
