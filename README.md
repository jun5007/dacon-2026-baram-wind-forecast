# BARAM 2026 Wind Power Forecasting

**제3회 풍력발전량 예측 AI 경진대회 - BARAM 2026** · 개인 참가 · 코드 아카이브

Physics-informed wind features, time-ordered validation and LightGBM ensembles for wind power forecasting.

[DACON 대회](https://dacon.io/competitions/official/236727/overview/) · [데이터](https://dacon.io/competitions/official/236727/data) · [평가 기준](https://dacon.io/competitions/official/236727/overview/evaluation) · [공식 리더보드](https://dacon.io/competitions/official/236727/leaderboard) · [DACON 프로필 (리하르)](https://dacon.io/myprofile/538894/competition) · [포트폴리오](https://jun5007.github.io/ko/) · [GitHub 프로필](https://github.com/jun5007)

## 30초 요약 / At a glance

| 항목 | 내용 |
|---|---|
| 공식 순위 | **43/985 (상위 4.4%)** |
| Public | 76위 · 0.65569 |
| 최종 점수 | 0.65307 |
| 제출 기록 | 193회 |
| 평가 기준 | 1-NMAE와 정산금획득률. Public 40%, Private 60% ([공식 설명](https://dacon.io/competitions/official/236727/overview/evaluation)) |
| 대회 기간 | 2026.07.06 ~ 2026.08.14 |
| 공개 범위 | 대회 후 정리한 재구성 노트북. 실제 제출 코드는 포함하지 않음 |

순위·제출 기록은 2026-12-25 공식 DACON 계정에서 확인했습니다. Public 점수와 최종 순위를 구분합니다.

> **이 노트북은 대회에 제출한 코드가 아닙니다.** Public 0.65569를 받은 V415의 핵심 아이디어를 공식 데이터만으로 처음부터 학습할 수 있게 대회 후 다시 정리한 버전입니다. 위 점수와 순위는 대회 제출 기록이며, 이 노트북으로 얻은 결과가 아닙니다.
>
> The public notebook is a post-competition rewrite of the main ideas, not the submitted code. The scores above come from the competition submissions.

## 문제와 접근 / Method

격자 기상 정보·풍속·wind shear 등의 물리 특성을 활용해 발전량을 예측했습니다.

아래는 공개 노트북의 처리 과정입니다. / Pipeline of the public notebook:

```mermaid
flowchart LR
  A["기상 예보<br/>LDAPS 16격자 · GFS 9격자"] --> B["공간 통계와<br/>물리 변수"]
  L["발전량<br/>설비용량으로 정규화"] --> C
  B --> C["2024년 검증<br/>과거로만 학습"]
  C --> D["LightGBM L1<br/>여러 seed 평균"]
  D --> E["그룹 3 하반기<br/>물리 보정 제한 반영"]
  E --> F["제출 형식 검사"]
```

## 데이터 / Data

| 자료 | 내용 |
|---|---|
| 출처 | [DACON 대회 데이터](https://dacon.io/competitions/official/236727/data). 저장소에는 포함하지 않음 |
| 입력 | LDAPS·GFS 격자 기상 예보 |
| 정답 | 발전 그룹 3개의 발전량, 2022~2024년. 그룹 3은 2022년 값이 없음 |
| 예측 대상 | 2025년 발전량 |

## 코드 및 문서 / Repository guide

- [재구성 Notebook](BARAM2026_physics_forward_validation_LightGBM.ipynb)
- [모델링 설명](DACON_게시글_제목_및_코드설명.md)

| 구분 | 대회 제출본 V415 (비공개) | 공개 노트북 |
|---|---|---|
| 기준 예측 | 이전 제출의 예측 파일을 사용 | 공식 데이터로 처음부터 학습 |
| 그룹 3 보정 | 하반기에 물리 모델 보정량을 제한해 반영 | 같은 아이디어를 다시 구현 |
| 점수 | Public 0.65569 | 측정하지 않음 |

## 실행 안내 / Setup

Python 3.10+, numpy, pandas, lightgbm이 필요합니다. 공식 `open/` 폴더를 노트북과 동일한 위치 또는 상위 경로에 준비하고 셀을 순서대로 실행합니다.

## 검증과 한계 / Verification & limitations

Notebook 1개에 저장 출력 없음; 공식 데이터 재실행 및 리더보드 점수 재현은 미검증. 대회 공식 업적 인증서를 확인함.

## 기여와 AI 활용 / Contribution

개인 참가 프로젝트입니다. 대회 중에는 실험 결과를 GPT에 정리해 다음 개선 방향을 검토하고, Codex로 코드 작성과 실험을 함께 진행했습니다. 대회가 끝난 뒤 저장소 문서 정리에는 Claude를 사용했습니다.

Individual entry. GPT was used to review results and plan next steps, and Codex to help write code and run experiments. Claude was used for repository documentation after the competition.

## 공개 원칙 / Data & licensing

대회 원본 데이터, 제출 CSV·ZIP, 모델 가중치, 개인 경로 및 비밀키는 배포하지 않습니다. 대회 규정과 원저작자의 권리를 우선합니다. 별도 오픈소스 라이선스가 지정되지 않았으며, 공개 열람 가능 여부와 제3자의 이용 허가는 다릅니다.

## 공개 저장소 정적 점검 / Static checks

- 공식 데이터 준비: [data/README.md](data/README.md)
- 초기 의존성 목록(버전 미고정): [requirements.txt](requirements.txt)
- `python scripts/verify_portfolio.py` — Python 구문, Notebook 구조/저장 출력, README 상대 링크, 일부 데이터 및 자격 증명 패턴 검토.
- GitHub Actions에서 같은 검사를 실행하도록 구성합니다. 실제 학습·추론, 의존성 설치 호환성, 점수 재현, 전체 보안 감사와는 구분합니다.
