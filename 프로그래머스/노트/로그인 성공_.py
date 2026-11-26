# 프로그래머스 — 로그인 성공_


def solution(id_pw, db):

    # 딕셔너리 변환
    dic = dict(db)  

    # 아이디가 없으면
    if id_pw[0] not in dic: return "fail"
    
    return "login" if id_pw[1] == dic[id_pw[0]] else "wrong pw"
