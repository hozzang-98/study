# 프로그래머스 — 스킬트리


def solution(skill, skill_trees):
    answer = 0  # 가능한 스킬트리의 개수를 셀 변수 초기화
    
    for skill_tree in skill_trees:  # skill_trees에 포함된 각 스킬트리별로 확인
        filtered = [s for s in skill_tree if s in skill]  # skill_tree에서 skill에 포함된 스킬만 추출
        
        # filtered가 skill의 순서대로 되어있는지 확인
        if filtered == skill[:len(filtered)]:  
            answer += 1  # 조건을 만족하면 가능한 스킬트리 개수 증가
    
    return answer  # 최종 가능한 스킬트리의 개수 반환
