# 🎬 Voo-ong (부엉) - 개인화 영화 추천 시스템

[![Portfolio Website](https://img.shields.io/badge/Portfolio_Deck-GitHub_Pages-2563eb?style=for-the-badge&logo=github)](https://Fradhyle.github.io/Voo-ong)
[![Python 3.14](https://img.shields.io/badge/Python-3.14-3776AB?style=for-the-badge&logo=python&logoColor=white)](#)
[![PostgreSQL](https://img.shields.io/badge/PostgreSQL-4169E1?style=for-the-badge&logo=postgresql&logoColor=white)](#)
[![FastAPI](https://img.shields.io/badge/FastAPI-009688?style=for-the-badge&logo=fastapi&logoColor=white)](#)
[![Docker](https://img.shields.io/badge/Docker-2496ED?style=for-the-badge&logo=docker&logoColor=white)](#)
[![Kubernetes](https://img.shields.io/badge/Kubernetes-326CE5?style=for-the-badge&logo=kubernetes&logoColor=white)](#)

> **타인의 리뷰 편향을 배제한 2,800만 건의 이용자 평점 데이터와 영화 제작진(Crew)·다중 장르 메타데이터를 결합한 개인 맞춤 영화 추천 시스템**  
> 📊 **2020년 발표 자료 아카이브:** **[https://Fradhyle.github.io/Voo-ong](https://Fradhyle.github.io/Voo-ong)**

---

## 📌 프로젝트 히스토리 및 재작성 안내 (Project Status & Roadmap)

본 리포지토리는 **2020년 팀 프로젝트로 진행했으나 서비스 연동 단계에서 미완성으로 남은 원본 코드**를 기반으로, 2026년 현재 포트폴리오용으로 **현대화 및 재작성(Rewrite)** 중인 프로젝트입니다. 기존 커밋 이력을 유지한 채 `main` 브랜치에서 단계적으로 개선하고 있습니다.

1. **2020년 — 초기 팀 프로젝트 (데이터 전처리 및 모델링 실험 진행 / 서비스 미완성)**
   * **환경:** Microsoft Azure IaaS → Oracle VirtualBox (`CentOS 7.7`, `Cloudera Manager CDH 6.3.1` / `Apache Ambari 2.7.4`, `MySQL 8` / `MariaDB`)
   * **진행 범위:** 2,800만 건 MovieLens 평점 및 IMDb·네이버 영화 데이터 전처리, Hive 적재, Keras 다중 레이블 분류 모델 실험(검증 정확도 `86.86%`)까지 수행
   * **아쉬운 점:** `NGINX + Node.js` 기반의 완성도 높은 웹 서비스를 목표로 했으나, 일정과 리소스 제약으로 최종 추천 API 및 웹 서비스 연동은 미완성으로 종료
2. **2026년 — 포트폴리오용 재작성 (진행 중)**
   * **목표:** 과도하게 복잡했던 클러스터(Hadoop/Hive) 의존성을 걷어내고, **재현 가능하고 실제로 동작하는 최소 기능 서비스(MVP)** 완성
   * **주요 변경 사항:**
     * OS 및 런타임 최신화: `CentOS 7` → **`Ubuntu`**, `Python 3.7` → **`Python 3.14`** (`pyproject.toml` 기준)
     * 데이터베이스 전환: `MySQL / MariaDB` → **`PostgreSQL`**
     * 코드 구조 정리: 실제 프로그램 로직이 담긴 `.ipynb` 노트북을 일반 `.py` 모듈로 전환 (실험·시연용 노트북은 `Examples/`에 분리)
     * 서비스 계층 단순화: **`FastAPI`** 기반의 최소 동작 API 구현
     * 인프라 학습 및 적용: **`Docker` / `Docker Compose`** 컨테이너화 후 **`Kubernetes`** 배포 구조 학습 및 적용
3. **⚠️ 외부 크롤링 대상 서비스 종료 안내 (`네이버 영화`)**
   * 한국어 영화 제목 및 제작 스태프 수집을 담당하던 `Apps/pylib/crawler.py` 및 관련 노트북은 구 **네이버 영화(`movie.naver.com`)** 의 고유 영화 코드 및 HTML DOM 구조를 기반으로 설계되었습니다.
   * 이후 **네이버 영화 웹사이트가 공식 폐쇄**됨에 따라 현재 실시간 크롤링은 동작하지 않으며, 멀티스레딩(`ThreadPoolExecutor`) 및 실패 코드 자동 재시도(Retry) 설계를 보여주는 아카이브 참고용으로 보존되어 있습니다.

---

## 🎯 기획 의도 및 핵심 접근 방식

* **기존 추천 시스템의 한계:** 대중적인 흥행작이나 타인의 리뷰·평점에 영향을 받아 이용자 고유의 취향이 희석되며, 주연 배우나 유명 감독 위주로만 추천이 이루어져 촬영·음악·무술 감독 등 영화의 분위기를 좌우하는 세부 제작진 및 복합 장르 특성이 누락됨
* **Voo-ong의 해결 방안:**
  1. **개인 평점 정규화(`MinMaxScaler`) 및 `4:2:4` 감성 구간화:** 타인의 리뷰를 배제하고 개인의 평점 분포를 긍정(`+1`), 중립(`0`), 부정(`-1`)으로 변환하여 개인별 19개 장르 선호도 가중치 매트릭스 산출
  2. **3대 이기종 영화 DB 스키마 통합:** 글로벌 데이터셋(**MovieLens** 2,800만 건 평점·태그 게놈, **IMDb** 영화·인물·직군)과 한국어 **네이버 영화** 데이터를 37개 표준 장르 매핑 기준으로 통합
  3. **다중 레이블 딥러닝 분류(Multi-Label Classification):** 2,275만 건의 선호 영화 데이터를 기반으로 이용자가 선호할 복합 장르 조합을 예측하는 신경망 모델 구축 및 옵티마이저(`SGD`, `Adam`, `Nadam`) 비교 검증

---

## 🛠️ 시스템 환경 비교 (2020 원본 vs 2026 재작성 목표)

| 구분 | 2020 초기 팀 프로젝트 (레거시) | 2026 재작성 목표 환경 |
| :--- | :--- | :--- |
| **OS / Infra** | Azure VM → VirtualBox (`CentOS 7.7`, 16GB RAM, 4 vCPU) | **`Ubuntu`** + **`Docker` / `Docker Compose`** → **`Kubernetes`** |
| **Data / DW** | `Apache Hadoop (HDFS)`, `Apache Hive`, `Apache Sqoop` | Python ETL 모듈 (`.py`) 기반 파이프라인으로 단순화 |
| **Database** | `MySQL 8` / `MariaDB` | **`PostgreSQL`** |
| **Service / Web** | `NGINX` + `Node.js v14` (설계 후 미완성) | **`FastAPI`** (최소 작동 추천·평점 API) |
| **Python 환경** | `Anaconda` (Python 3.7) | **`Python 3.14`** (`pyproject.toml` 기반 관리) |
| **코드 아키텍처** | **Jupyter Notebook (`.ipynb`)** 중심 | 실행 로직의 **`.py` 모듈화** (`Examples/` 노트북 분리) |

> **회고 (2020년 웹 서버 설계):** 당시 교육 과정에서는 `Flask` 단독 또는 `Tomcat + Flask` 구성을 권장했으나, VM 사양 제약을 고려해 `NGINX`(리버스 프록시) + `Node.js`(비동기 처리) 구성을 독자적으로 시도했습니다. 다만 초기 구축 난이도로 인해 서비스 연동까지 마무리하지 못했고, 2026년 재작성에서는 Python 생태계와 자연스럽게 이어지는 **`FastAPI`** 로 방향을 전환했습니다.

---

## 🚀 재작성 로드맵

- [ ] **환경 및 저장소 정비:** `README.md` 개편, 불필요한 레거시 파일 정리, `pyproject.toml` 및 CI 워크플로 점검
- [ ] **DB 스키마 이관:** `Hive QL/` 및 기존 테이블 구조를 `PostgreSQL` DDL로 전환
- [ ] **파이프라인 모듈화:** 전처리·원핫 인코딩·선호도 계산 노트북을 일반 `.py` 모듈로 이식
- [ ] **최소 작동 API 구현:** `FastAPI` + `PostgreSQL` 연동 (`/health`, `/movies/{movie_id}`, `/recommendations/{user_id}`, `/ratings`)
- [ ] **컨테이너화 (Docker):** `FastAPI` 앱 `Dockerfile` 작성 및 `Docker Compose`로 API + `PostgreSQL` 통합 실행
- [ ] **오케스트레이션 (Kubernetes):** 로컬 클러스터 기반 `Deployment`, `Service`, `ConfigMap/Secret`, `PVC/StatefulSet`, 배치용 `CronJob` 구성 학습 및 적용

---

## 📂 디렉터리 및 주요 파일 구조

*현재 리포지토리 기준 구조이며, 재작성 진행에 따라 지속적으로 갱신됩니다.*

```text
Voo-ong/
├── .github/workflows/                # 코드 포맷팅 및 정적 배포 워크플로 (format.yml, static.yml)
├── pyproject.toml                    # Python 3.14 프로젝트 설정 및 의존성 관리
├── index.html / Assets/              # GitHub Pages 포트폴리오 정적 페이지 및 리소스
├── Apps/                             # 데이터 수집·RDB 적재 Python CLI 패키지 (리팩토링 대상)
│   ├── main.py                       # CLI 진입점
│   └── pylib/                        # 설정, 크롤러, 파일 로더, DB 제어 모듈
├── Examples/                         # 학습·실험·시연용 Jupyter Notebook 아카이브
│   ├── ALS.ipynb
│   ├── Keras Collaborative.ipynb
│   ├── PyHive Example.ipynb
│   ├── 머신, 딥 러닝 테스트.ipynb
│   └── 추천 테스트.ipynb
├── Hive QL/                          # [2020 레거시] Hive DDL/DML 스크립트 (PostgreSQL 이관 참고용)
├── 발표 자료/                         # [2020 레거시] 발표용 PPTX 및 구축 과정 캡처 자료
├── insert_imdb_professions.py        # IMDb 인물 직업 데이터 적재 스크립트
├── MovieLens *.ipynb                 # [전환 대상] 전처리·원핫 인코딩·선호도 테이블 노트북
├── Multi Label Classification.ipynb  # [전환 대상] Keras 다중 레이블 분류 모델 실험 노트북
├── 네이버 영화 인물 직업 테이블에 값 입력.ipynb
└── 딥 러닝 결과물.ipynb
```

---

## 📊 딥러닝 모델링 및 실험 결과 요약 (2020 기준)

* **학습 데이터 규모:** 원천 평점 **2,800만 건** 중 부정 평가를 제외한 **2,275만 건** (Train **17,069,567건** / Validation **5,689,856건**)
* **신경망 구조:** `Input(19개 장르 선호도)` → `Dense(5000, ReLU)` → `Dropout(0.1)` → `Dense(600, ReLU)` → `Dropout(0.1)` → `Dense(Output, Sigmoid)`
* **손실 함수 및 배치 설정:** `binary_crossentropy`, `batch_size = 5000`, `epochs = 10`, `workers = 80 (multiprocessing)`

| Optimizer | 세부 하이퍼파라미터 | 훈련 정확도 (Train Acc) | 검증 정확도 (Val Acc) | 검증 손실률 (Val Loss) |
| :--- | :--- | :---: | :---: | :---: |
| **SGD** | `lr=0.01, momentum=0.9, decay=1e-6, nesterov=True` | 0.8683 | 0.8685 | 0.3168 |
| **Adam (Best)** | Adaptive Moment Estimation (Default) | **0.8685** | **0.8686** (최고 0.8687) | **0.3154** |
| **Nadam** | Adam + Nesterov Momentum | 0.8684 | 0.8685 | 0.3159 |

---

## 🔗 참고 자료 및 데이터 출처 (References)

* **Datasets:** [GroupLens MovieLens Datasets](https://grouplens.org/datasets/movielens/) / [IMDb Non-Commercial Datasets](https://developer.imdb.com/non-commercial-datasets/) / [KMDb](https://www.kmdb.or.kr/) / [KOBIS](http://www.kobis.or.kr/)
* **Current Stack (2026 Rewrite):** [Python 3.14 Docs](https://docs.python.org/3.14/) / [FastAPI Docs](https://fastapi.tiangolo.com/) / [PostgreSQL Docs](https://www.postgresql.org/docs/) / [Docker Docs](https://docs.docker.com/) / [Kubernetes Documentation](https://kubernetes.io/docs/home/)
* **Legacy Env (2020 Archive):** [Miniforge (conda-forge)](https://conda-forge.org/download/) / [MySQL Yum Repository Guide](https://dev.mysql.com/doc/mysql-yum-repo-quick-guide/en/) / [Cloudera Documentation](https://docs.cloudera.com/documentation/enterprise/latest/topics/introduction.html)
* **Docs & Papers:** [Keras Collaborative Filtering for Movie Recommendations](https://keras.io/examples/structured_data/collaborative_filtering_movielens/) / [Scalable Realistic Recommendation Datasets through Fractal Expansions (arXiv:1901.08910)](https://arxiv.org/abs/1901.08910)