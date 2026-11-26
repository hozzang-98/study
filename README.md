# SearchSpeed_SearchEngine

검색 엔진(Google / Naver / Daum)과 사용자에 따라 검색 소요 시간에 차이가 있는지 이원배치 분산분석으로 검정한 실험계획법 프로젝트.

## 데이터

- `searchtime.csv` (레포 미포함): SearchEngine(3수준), person(a~f, 6수준), time(초). 총 72건 (조합당 4회 반복)

## 방법

`main.ipynb` 하나로 구성. statsmodels `ols('time ~ SearchEngine * person')` + `anova_lm`.

1. 원 데이터 ANOVA 후 가정 검정: 정규성(KS 검정 p=0.001), 등분산성(Bartlett p=1.9e-06) 모두 불만족
2. time을 log 변환 후 재검정: Bartlett p=0.525로 등분산성 만족, KS p=0.041로 정규성은 여전히 미달. 독립성은 가정
3. log 변환 모델로 가설 검정 및 Bonferroni 사후검정(t-test)

## 결과

log_time 기준 ANOVA

| 요인 | F | p-value | 판정 (0.05) |
| --- | --- | --- | --- |
| SearchEngine | 5.200 | 0.0086 | 유의 |
| person | 2.422 | 0.0472 | 유의 |
| SearchEngine:person | 1.796 | 0.0836 | 유의하지 않음 |

사후검정 (Bonferroni 보정 p-value): Daum-Google 0.0303 (유의), Daum-Naver 0.1471, Google-Naver 1.0 (유의하지 않음)
