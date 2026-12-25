# BARAM 2026 Wind Power Forecasting

제3회 풍력발전량 예측 AI 경진대회 — 개인 데이터 과학 경진대회 프로젝트

## Competition results / 공식 성적

| 항목 | 결과 |
|---|---|
| 공식 순위 | 43 / 985 (상위 4.4%) |
| 제출 이력 | 193회 |
| 점수 | Public 0.65569 / 최종 0.65307 |

- [DACON 대회 페이지](https://dacon.io/competitions/official/236727/overview/)
- [DACON 공식 참가 프로필 (리하르)](https://dacon.io/myprofile/538894/competition)
- 확인 기준: 2026-12-25. 순위는 공식 프로필 기준이며 제출 기록의 Public 점수와 최종 순위는 구분합니다.

## Approach / 문제 및 실험

격자 기상 정보, 풍속·wind shear 기반 물리 파생변수, 시간순 검증 및 LightGBM 앙상블.

## Repository contents / 구성

- 단일 재현용 노트북 `BARAM2026_physics_forward_validation_LightGBM.ipynb`
- `DACON_게시글_제목_및_코드설명.md` — 모델링 설명

## Reproducibility / 재현성

공식 open/ 데이터를 별도로 준비해야 합니다. 제공된 노트북은 전체 대회 이력의 모든 버전을 포함하지 않습니다.

대회 원본 데이터, 제출 결과 파일, 모델 가중치 및 비밀키는 저장소에 포함하지 않습니다. 코드 공유 및 이용은 대회 규정과 원저작자의 권리를 우선합니다. 별도 오픈소스 라이선스는 지정하지 않았습니다.
