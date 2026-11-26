# 프로그래머스 — 베스트앨범


from collections import defaultdict

def solution(genres, plays):
    genre_play_dict = defaultdict(int)  # 장르별 총 재생 횟수 저장
    song_dict = defaultdict(list)  # 장르별 (재생 횟수, 고유번호) 저장

    # 한 번의 반복문으로 모든 데이터 저장
    for i, (genre, play) in enumerate(zip(genres, plays)):
        genre_play_dict[genre] += play
        song_dict[genre].append((play, i))

    # 장르를 재생 횟수 기준으로 정렬
    sorted_genres = sorted(genre_play_dict.keys(), key=lambda g: genre_play_dict[g], reverse=True)

    answer = []
    for genre in sorted_genres:
        # (재생 횟수 내림차순, 고유번호 오름차순) 정렬 후 상위 2개 추출
        best_songs = sorted(song_dict[genre], key=lambda x: (-x[0], x[1]))[:2]
        answer.extend([idx for _, idx in best_songs])

    return answer
