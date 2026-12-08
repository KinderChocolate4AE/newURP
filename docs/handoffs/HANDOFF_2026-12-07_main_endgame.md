# HANDOFF — main → 새 main 세션: 연구 종결 단계 (2026-12-07)

> 이 문서는 새 main 세션이 맥락 없이 읽고 바로 일할 수 있게 쓴 인계다. 순서대로 읽는다:
> ① `C:\Users\Teemo\Desktop\ANDES\URP\CLAUDE.md` (일하는 방식 정본 — §10 "현재 상태" 는 10-30 기준으로 낡았다, 이 문서가 우선)
> ② 메모리 `MEMORY.md` (★ 항목, 특히 `urp-endgame-award-startup-leave`, `label-unverified-no-bolt-on`)
> ③ 이 문서 ④ `docs/146` (E10 계약 — **v1.1 §A 가 현행**) ⑤ 노트 `temp_research_note/2026-11-19a_*`
>
> ⛔ **서버 (server4·5·6) 사용 금지 — 사용자가 명시적으로 허락하기 전까지 ssh 접속 포함 어떤 서버 작업도 하지 않는다** (사용자 12-07: 서버 이동 작업 중).

## 0. 한 줄 상태

**연구 마무리 단계.** 해석 층 (χ 경계·붕괴·비이상성 접힘) 은 닫혔고, 학습 층은 "적응 레드팀 앞에서 바닥" 까지 닫혔다. **남은 실험은 E10 하나** — v1.1 (12-07 개정) 은 **신청서 가설 두 개의 시험 형태**: H1 포획 가능성으로 발사 대 학습한 거리로 발사, H2 게이트 아래 경로 제한기 있음 대 무력화 (+ 낮은 χ 수준). 봉인 완료·생산 전. **사용자 목표 = 계획의 기승전결을 닮은 양성 결과** (단, 판정은 봉인대로 — 음성이면 음성으로 쓴다). 서버는 **사용자 허락 전 사용 금지**. 동시에 **URP 최종보고서 (영문) 집필 시작 시점**이다.

## 1. 일정 (가까운 순)

| 날짜 | 무엇 | 상태 |
|---|---|---|
| 12/8 (화) | 서버 사용 가능 → E10 일치 검증 마무리·처리량 측정 → 생산 착수 | 대기 |
| ~12/11–12 | E10 생산 완료 → 정본 평가 → 판독 (main) | 예정 (처리량 측정 후 확정) |
| **12/18** | URP 연구 종료 | 고정 |
| **12/28 (월)** | URP 최종 제출 패키지 (양식 날짜 기준; 오리엔테이션 "종료 후 1 주 이내") — §4 | 양식 수령 완료: `newURP/01. 2026 Summer&Fall URP/` |
| 2027-02 말 | URP 연구성과발표회 (전원 요약문 + 포스터, 구두발표자는 지도교수 최종평가표로 선정) | 목표 = 포상 |
| 미정 | arXiv 프리프린트 (보고서 기반, 시점은 지도교수 상의) | — |

완료: KSAS 2026 추계 구술 (11/11) · **공사 미래항공우주학술대회 본선 — 한화에어로스페이스 장려상 (상금 100만원)** (11/25, 정책/전략 분과, 원고 "그물 요격기의 요구 성능 기준과 적응형 레드팀 평가") · AIAA AVIATION 2027 abstract 는 **내지 않음** (10-31 결정, 휴학 시 완주 불가).

사용자 상황: 다음 학기 창업 휴학 가능 (모두의창업2 건설 효율화 · D2SF 논비전 월드모델). 연구의 역할 = **깨끗한 종결** (보고서 + arXiv + 교수님 마무리 보고). 휴학 중 새 장기 연구 (Paper 2) 는 열지 않는 것을 권고해 왔다.

## 2. 연구 서사 — 기승전결

### 기 (起) — 처음 질문 (2026-05-27 URP 신청서)
- 그물 포획 대드론. 가설 1: 포획 가능성을 거리·각도 (C0) 가 아니라 상대속도·LOS rate·선회 한계까지 넣은 동역학적 집합 (C0→C2) 으로 정의해 목표로 삼으면 기하 조건만 쓰는 선행 연구 (Huh et al. 2026, Machines 14(4):413) 보다 낫다.
  가설 2: 경로 제한기 (path-limiter) 와 그물 포획기의 역할을 나누면 동종 편대보다 낫다.
- **그물 전개 지연 (C3) 은 "후속 연구로 분리"** 라고 적었다 — 이것이 연구 전체의 주인공이 된다.

### 승 (承) — 지배 변수의 발견과 해석 층 (닫힘)
| 결과 | 숫자 | 층 | 근거 |
|---|---|---|---|
| 포획 지연 회피수 χ = aτ²/(2ρ) 하나로 판정 | — | 정의 | KSAS 게재본 · docs/140 |
| **존재 경계** χ\*_geom = cosθ/(1+sinθ) = 0.808: 넘으면 최대 기동으로 즉시 회피하는 위협에 대해 발사 위치·조준·시점과 무관하게 보장 순간이 없다 | 0.808 | 모든 전략에 대한 기하 명제 | KSAS (게재본 지위는 **단측 상계**) |
| **실용 창** χ\*_T = χ\*_geom·(1 − T_req·V/R): 창 길이는 χ 와 R/V | 반응 여유 0.2 s 에서 χ ≤ 0.355 (정면 기하) | 가장 불리한 정면 기하의 설계 기준 | 공사 원고 (docs/140) |
| **E4 붕괴**: τ·a·θ·R 네 손잡이로 같은 χ 를 만들면 프로브 창이 같다 | 5 묶음 중 4 붕괴 (`COLLAPSE_PARTIAL`; 실패 = ρ 2.94 묶음, R 계열 이탈 spread 1.71 > 1.5 tick) | 측정 창 (프로브 층) | docs/133 판독 · `artifacts/fs1/e4/readout.json` |
| **E9 비이상성 접힘**: 추적 지연 L·조준 오차 δ 를 χ_eff = a(τ+L)²/(2R·tan(θ−δ)) 로 접어도 창을 과대 예측하지 않는다 | L·δ·결합 **모두 `FOLD_CONSERVATIVE`**, 20/20 셀 gap ≥ 0 (δ 는 gap 0, L 은 최대 +2 tick 보수적). τ_r (회피 반응 지연) 은 해석으로 a(1−τ_r/τ)² 와 동치 → E4 a 계열로 이미 덮임 | 프로브 층 · 지연을 노리도록 적응한 공격자 아님 | docs/144 §8 · `artifacts/fs1/e9/readout.json` (실행 2, 수확 ce1ffb3) |
| 가설 1 의 답 | C1·C2 의 선회 제한 항은 지배항 vτ 의 약 1/8 — 실험 없이 기하 계산으로 대체됨 | 해석 | 노트 10-19a (현실성 멈춤선) |

### 전 (轉) — 학습 방어는 적응 회피자 앞에서 바닥 (닫힘) → 그런데 기회는 있었다
| 결과 | 숫자 | 근거 |
|---|---|---|
| 정합 레드팀 상대 학습 방어 천장 | 공사 원고 문구: 중앙값 10% 미만 (레드팀 1e7), 예산 3 배에서 약 3% (미수렴) | docs/140 · 동결 표 `artifacts/paper1/freeze_1018.md` (F20 표기 정정 플래그: 계약 앵커는 b1 22, orig 20 아님) |
| **R1 레드팀 예산**: `BUDGET_UNDERTRAINED` | d = b1 − b3 중앙값 14, 15/15 양수, 천장 중앙값 b1 22 → b3 8 /240, 2e7→3e7 에서도 10/15 하락 → 모든 천장은 **상한 추정 ("≤")** | docs/138 판독 |
| **E8 고정 χ 가속 스윕**: `CEILING_FALLS_WITH_a` | β −7.53 / ln a, 97.5% CI [−12.39, −3.11], 점별 중앙값 11/20/6/6 (단조 아님) → **도달 수준은 χ 로 붕괴하지 않는다** (민첩성 묶음; Λ 단정 금지) | docs/139 판독 |
| E3 지도 (가속비 0.35–1.4 × 속도비 0.8–1.25, 기준 그물 χ 0.52) | 고정 공격자 상대 156–240/240 → 정합 레드팀 상대 **15 칸 전부 0–4/240** | `artifacts/fs1/e3/stage1/stage1_readout.json` |
| 그물 변형 5 종 (χ 0.085–0.255) | 정합 천장 중앙값 14–22/240 (≈6–9%) 에서 포화 | docs/129 E7-b 판독 |
| 협력 (가설 2) | 학습 세계에서 **범위 명시 NULL** (E7-c) · 스크립트 탐색 세계에서는 limiter 제어 기회 +0.370 (탐색 기반 도달 벤치마크, 상한 아님) | docs/130 · R2b 브리프 r4 |
| **절단선**: "필요조건은 해석이 정하고, 도달 수준은 적응 회피자가 정한다" | E4 (붕괴) + E8 (비붕괴) 가 데이터로 증명 | 노트 10-19a |
| **전환점 (탐색, 원고 근거 아님)**: 그물 변형 평가 기록을 판 단위로 재집계 | 정합 레드팀 상대 학습 방어: **보장 tick 이 있던 판 28–56% vs 그물 포획 5–11%**. 실패 3 종 = 기회 있는데 미발사 / 창 지난 뒤 늦은 발사 (6–8 m) / 기회 없는 판에서 이른 발사 (13–15 m, 전체의 40–55%). 포획한 발사는 9–10 m → **병목 = 발사 결정** | 노트 11-19a §3 (사후 재집계 — 봉인 판정 아님) |

### 결 (結) — E10 v1.1 이 정한다 (봉인, 생산 전)
- **질문 (v1.1)**: H1 — 포획 가능성 (보장 판정) 으로 발사하는 학습 방어 (G) 가 학습한 발사 거리로 쏘는 학습 방어 (U) 보다 그물 포획이 많은가. H2 — 게이트 아래 경로 제한기 (G) 가 무력화 (I) 보다 많은가. 수준 — G 가 χ 0.13 에서 열리는가. 모두 각 방어 전용 레드팀 3e7 상대.
- **사용자가 원하는 결 (양성 가정)**: "거리 기준 학습 방어는 적응 회피자 앞에서 무너지지만, 포획 가능성으로 발사를 정하면 열리고, 경로 제한기가 몰아넣기로 보탠다 → χ × 방어 종류 승률 표" — 신청서의 "속도×기동성 heatmap 에서 더 높은 포획률" 과 같은 구조. 보고서는 이 결을 **기본 골격**으로 설계하되, 숫자 자리는 비워 두고 음성 분기 (docs/146 §A.4) 를 함께 준비한다.
- (v1 질문) 방어는 학습하되 **발사만 포획 술어로 게이트** (`FS1Spec.fire_gate="robust"`) 하면, 그 방어 전용 레드팀 상대로, χ 가 낮을수록 포획이 오르는가 — v1.1 에서 수준 판정 + 보고로 흡수.
- **결과별 결 (결과 전 고정, docs/146 §0)**:
  - `GATE_OPENS` + `ORDER_SUPPORTED` → **양측 검증**: 해석이 안 된다는 곳 (χ 0.52) 은 안 열리고, 된다는 곳은 해석 게이트로 열린다. URP 의 얼굴 그림 = χ × 방어 종류 "승률 표" (레드팀 예산 조건 병기). 학회 질의 "게임 이론상 승률 표" 에 대한 답.
  - `GATE_NULL` → 적응 공격자가 보장 집합을 통째로 우회 = 병목은 창의 존재가 아니라 **창으로 몰아넣기** → 원래 가설 2 (경로 제한기) 가 정확한 후속 질문이 된다 (보고서 "후속 연구" 절; 지금 새로 열지 않는다).
  - `BUDGET_UNDERTRAINED` → 모든 숫자를 "≤" 로, 열림은 예산 조건부로.
- 어느 쪽이든 보고서의 결이 선다. **E10 결과를 기존 그림·원고에 덧붙이지 말고** 별도 계약 결과로 보고한다.

## 3. E10 — 현황과 실행 순서

**봉인 (현행 v1.2)**: docs/146 §A.0 + §A, manifest **`03ba3bd93c2878f5`** (v1 `aadc712e38a8199e` → v1.1 `7a7560e0a8f7796e` → v1.2, 모두 생산·결과 없이 개정). v1.2 = 게이트 칸 (G·I) 에서 FCS 가 arm 행동도 무시 → **G·I = 학습 위치 + 해석 발사**, U = 10월 레시피 (학습 arm·발사 거리). 칸 G (게이트, χ 0.52/0.231/0.13) 15 + U (게이트 없음, χ 0.231/0.13) 10 + I (게이트 + limiter_inert, χ 0.13) 5 = **30 slot**, seed 40–44, **전 칸 교전 규칙 post_shot**, 레드팀 det 3e7 (1e7·2e7 스냅샷, jseed G 335000 / U 336000 / I 337000 + idx·100 + seed), 평가 seed 380000 + idx·1000 (같은 점이면 칸 공통). 판정: P-E10a `GATE_OPENS` · P-E10h1 `VIABILITY_GATE_HELPS` (χ 0.13, G − U 중앙값 ≥ 13 ∧ 4/5 양수) · P-E10h2 `LIMITERS_HELP_UNDER_GATE` (G − I 같은 규칙) + 예산 조건 라벨. 등록 예측: 수준·H1 지지, **H2 는 미지지 쪽이 더 가능성 높음** (게이트 없는 E7-b 15 slot 의 limiter 의존 보장 tick 0). 라벨 테스트 `tests/test_fs1_e10_gate.py` 10 종.
게이트 아래 FCS 는 r_fire 행동을 무시하고 16 m 안에서 항상 요청 (BC 교사의 12 m 가 기준 그물만 깎아 예측을 돕는 교란 제거 — 사용자 설명·동의 11-19).

**정본 게이트**: 랜딩·테스트 완료 (기본값 비트 동일, 회귀 green).

**JAX 포트 (worktree `newURP-jax`, 브랜치 feat/fs1-jax)**: 11-19 에 main 병합 (96af144) + 게이트 미러 코드·parity 테스트 (`test_e10_gate_episode_parity`) 작성됨 — **미커밋**. 수정 파일: `shepherd/fs1_jax/{world,train,bench}.py`, `tests/{make_golden_fs1_jax,test_fs1_jax_parity}.py`.
**12-07 main 이 로컬 CPU 에서 E10 golden 생성 + parity 스위트 실행을 시작했다** — 결과는 이 문서 §8 에 덧붙임 (없으면 새 세션이 직접 확인: `cd newURP-jax && ../newURP/.venv/Scripts/python tests/make_golden_fs1_jax.py --fire-gate=robust && ../newURP/.venv/Scripts/python -m pytest -q tests/test_fs1_jax_parity.py`).

**실행 순서 (12/8~)**
1. parity green 확인 (기존 게이트 parity + **게이트 × post_shot, 게이트 × inert 조합**) → JAX worktree 커밋 (git 은 newURP-jax 에서만). 실패 시 생산 금지, 원인부터. 여기까지는 로컬 CPU.
   ⛔ 2 번부터는 **사용자의 서버 허락 후에만**.
2. server4 에 JAX 코드 동기 (`/data/hjhong/fs1jax/code*` 관례 — 10월 생산 로그 노트 10-14a·핸드오프 10-08 참조), 서버 GPU 에서 parity 재확인 (서버 기종 4090 ≠ parity seal 기종).
3. **처리량 smoke**: 게이트 on 은 16 m 안 매 tick 판정 호출 → 게이트 off 대비 steps/s 측정. **멈춤 조건: off 의 절반 미만이면 일정 재산정 후 사용자 결정.**
4. **평가 재현성 preflight**: 같은 slot 을 정본 eval (`--env-seed 0`) 로 두 번 → `episodes.jsonl` 동일해야 (E9 교훈: torch 전역 RNG).
5. 생산 30 slot (칸별 세계 플래그를 전 단계에: 새 BC 3000 eps → arm C-① 레시피 1.1e8 → det 레드팀 3e7 + 스냅샷, 칸별 jseed). GPU 1 장 규칙 (2 장은 사용자 명시 결재).
6. main 이 정본 평가 (`--fire-gate <칸> [--limiter-inert] --limiter-roe post_shot --mu 0.35 --nu 1.0 --stack r4p --coop-window --env-seed 0`, seed0 380000 + idx·1000) → manifest `verdict()` 로 판독 → docs/146 판독 절.

**시간 위험과 사전 결정 (사용자에게 먼저 물을 것)**: 10월 그물 변형 생산은 15 slot ≈ 하루 (레드팀 1e7). E10 v1.1 은 **30 slot** · 레드팀 3e7 · 게이트 판정 부하 → GPU 1 장이면 4–5 일, 2 장이면 2–3 일 추정 (처리량 측정 전). 서버 허락 시점에 따라 판독일이 정해진다 — 12/28 제출에 넣으려면 늦어도 ~12/20 판독. 처리량 smoke 후 12/14 안에 못 끝날 것 같으면, **결과를 보기 전에** 다음 중 하나를 사용자와 정한다:
(a) GPU 2 장 (사용자 결재) · (b) 보고서에는 "진행 중" 으로 쓰고 결과는 arXiv 판에 · (c) 생산 전 계약 개정 (seed 축소 등 — 판정 문턱도 함께 재봉인, 결과 비노출 상태에서만).

## 4. URP 최종보고서 (영문) — 제출 패키지

**양식 폴더**: `newURP/01. 2026 Summer&Fall URP/` (12-07 수령 확인)

| # | 파일 | 내용·요건 | 누가 |
|---|---|---|---|
| 1 | `1. Final Report_Individual Research Project.docx` | 영문. 표지 = 연구주제 (국문·영문), 학과/이름/학번, 연구기간 **June 29 – December 18, 2026**, 지도교수·조교 서명, 제출일 **December 28, 2026**. 목차 예시: Abstract (1 쪽, 보고서 없이 읽혀야 함 — 이론 연구는 문제·분석 과정·후속 연구에 미치는 요인) → 1 Research Background → 2 Research Purpose → … → 5 Conclusion → 6 Future Research Plan & Proposal → 7 References. 그림은 아래에 설명 필수, 큰 자료는 별도 첨부 | 본문 = 사용자, 구조·그림·표·숫자 = main |
| 2 | `2. URP_정산서 양식(개별).xlsx` (+ `2-1` 샘플 pdf) | 연구비 사용명세 (당초/현재 예산·집행·잔액, 비목별 명세, 건별 영수증·증빙 첨부), 수행자·지도교수 서명 | 사용자 (Claude 구독 증빙 = 바탕화면 `LiCS_홍현준_클로드구독증빙_26xx` 폴더들) |
| 3 | `3. URP Research Note(2026).docx` | 연구노트 양식 (실험명·목적·기록자·확인자 서명·날짜). 기존 `Desktop/ANDES/URP_연구노트_홍현준.docx` 있음 | 사용자 (main 은 작업일 노트 `temp_research_note/` 를 원자료로 제공 가능) |
| 4 | `4. URP_Abstract_NAME.docx` (+ `4-1` 샘플 png) | 발표회 책자용: 연구자·지도교수·조교·제목 + **약 10 줄 초록, 그림 포함 1 쪽 이내** (샘플 = 초록 + 그림 1 개) | 사용자 (그림 후보 = main) |
| 5 | `5. URP 프로그램 내용 변경 신청서(주제변경).hwp` | 연구주제 변경 전/후 (국문·영문) + 변경 사유, 신청자·지도조교·지도교수 서명 | **제출 안 함 — 사용자 결정 12-07: 제목 유지** |

**주제변경 신청서 판단**: 신청서 등록 제목은 "이종 다중 에이전트의 동역학적 포획 가능성 기반 그물 요격 Counter-UAS 연구 / Counter-UAS Net-Capture Interception via Dynamic Capture Viability Shaping for Heterogeneous Multi-Agent Systems". 실제 기여는 χ 성립가능성 경계 + 적응형 레드팀 평가이고, 이종 협력은 범위 명시 NULL 이다.
(a) 제목 유지 — 서류 없음, 보고서 서론에서 "계획 → 무엇이 왜 바뀌었나" 를 서사로 (기승전결의 기). 등록 제목의 "dynamic capture viability" 는 넓게 보면 여전히 맞다.
(b) 변경 신청 — 표지 제목이 실제 기여와 일치. 변경 후 후보 (사용자가 정할 것): "그물 포획 대드론의 성립가능성 경계와 적응형 레드팀 평가 / Feasibility Boundaries and Adaptive Red-Team Evaluation of Net-Capture Counter-UAS Interception".
→ **사용자 결정 (12-07): (a) 제목 유지.** 보고서 서론에서 계획 → 변화 → 이유를 서사로 푼다.

### 보고서 작성 원칙

- **누가 무엇을**: 본문은 사용자가 쓴다 (CLAUDE.md §8 — main 은 설계도·표·그림·숫자 확인까지; 영문 보고서도 같은 원칙으로 진행하되 첫 대화에서 사용자에게 확인).
- **구조 제안 = 신청서 대비형 + 기승전결**: Introduction (신청서의 질문·가설 2 개, C3 를 미뤘던 사실) → Formulation (χ, 존재 경계, 실용 창) → Analytic results (E4 붕괴, E9 접힘, 가설 1 답) → Learned defense vs adaptive red team (천장·예산·E8 비붕괴·협력 NULL) → E10 (양성 쪽 검정) → Discussion (절단선, 신청서 산출물 5 개 대비표) → Limitations → Future work.
- **그림·표 후보** (기존 산출물 재사용 우선): F2 (τ, a) 영역도 (`scripts/paper1_figs.py`) · 프로브 창 그림 (fig3_window) · E4 붕괴 · 천장-예산 곡선 (R1) · E8 · E10 승률 표 (판독 후) · 신청서 대비표.
- **숫자는 코드 재계산만**: `viz/gongsa_freeze.py` 방식의 freeze 스크립트를 보고서용으로 하나 만들어 모든 숫자를 원자료에서 다시 뽑는다. 동결 표의 기존 CHECK 2 건 (가정 민감도 1.02% ≠ "≤1%", 독립 방어 세트 하한 2.0 vs 1.9) 과 F20 표기 정정 플래그를 이어받는다.
- **어휘 규율** (CLAUDE.md §6): 협력·창발·충분조건·worst-case (행동 층)·"실측 기반"·"upper bound" (측정 창)·단독 "불가능"/"보장할 수 없다" 금지 → "최대 기동으로 즉시 회피하는 위협에 대해 보장 순간이 없다". 영문에서도 같은 뜻으로 (e.g. "no guaranteed-capture instant against a threat that evades at maximum acceleration immediately"). 라벨이 아니라 수치 + 조건을 옮긴다.
- **docs/145 (실물 앵커 대조) 는 ⚠미검증** — 보고서에 넣지 않는다 (사용자 지시 10-31). 넣으려면 검증 항목 (그림 판독, t = 0 정의, 콘 기하) 을 닫고 결재.

## 5. 미결·정리 항목

| 항목 | 상태 | 할 일 |
|---|---|---|
| URP 보고서 양식 | **수령 완료** (`01. 2026 Summer&Fall URP/`) | §4 패키지 5 종 진행 |
| 주제변경 신청서 | **제출 안 함 (제목 유지, 12-07)** | — |
| 공사 본선 (11/25) | **한화에어로스페이스 장려상 + 100만원** | 보고서 산출 목록·발표회 소개에 반영 |
| JAX E10 포트 | 미커밋 | §3-1 |
| docs/145 | 미검증, 미커밋 | 그대로 두거나 사용자 결정 |
| docs/141 (지도교수 야간 민감도 초안) | **사용자 지시: 커밋 금지** | 손대지 않음 |
| 공사 산출물 (docs/140·142·143, 텍스트 초안, gongsa_v4 그림, 루트 pdf/hwp) · `KSAS 2026/` 폴더 | 미커밋 | 커밋 여부 사용자 결정 |
| CLAUDE.md §10 "현재 상태" | 10-30 기준, 낡음 | 사용자 파일 — 갱신 제안만 |
| 메모리 `advisor-session-standing-state` | 10-30 기준 (AIAA 리뷰 대기 등 낡음) | 갱신 |
| 지도교수 세션 | AIAA 를 안 낸다는 결정 전달 여부 불명 | 필요 시 메시지 (첫 줄 세션 확인 문구) |
| 동결 표 F20 "20 → 8" 표기 | 정정 플래그 (계약 앵커 b1 22) | 보고서 freeze 에서 반영 |

## 6. 규율·함정 (이번 주기에 실제로 일어난 것)

- **재현성**: 공격자 `act()` 는 torch 전역 RNG 로 샘플링한다. 프로브·평가에서 torch 시드를 안 심으면 실행 간 rollout 재현이 안 된다 → E9 실행 1 이 wiring 관문에서 VOID (격리 `artifacts/fs1/e9_quarantine_2026-11-19`, 창 값 미열람). 새 계약은 preflight 로 확인.
- **판독은 main 이 원자료에서 재구성** — 서버 readout 을 그대로 믿지 않는다 (E9 에서 로컬 재구성 = 서버와 동일 확인).
- **봉인 전 자기 교정** 은 문서에 남긴다 (E10: 항상 참인 라벨 단언 제거, BC r_fire 12 m 교란 제거).
- **미검증 라벨·덧붙이기 금지**: 새 탐색 결과는 ⚠미검증 + "쓰지 않는 것" 절. 일치·근접을 충실도 확증으로 읽지 않는다 (메모리 `label-unverified-no-bolt-on`).
- **게이트를 늘리지 말 것** (CLAUDE.md §4). 종결 단계에서 새 계약은 E10 하나로 끝낸다. "리뷰어가 물을지 모르니" 실험 금지.
- 사용자는 순수 규칙 방어를 내켜하지 않았다 → E10 은 "학습 + 발사 게이트" 절충안 (사용자 승인).

## 7. 서버·환경

- server4 (RTX 4090 × 2, 저장소 `/data/hjhong/l2/newURP`, JAX `/data/hjhong/fs1jax`, venv `.venv-l2`) · server5·6 (RTX 4500 Ada × 2, server5 에 `/data/hjhong/fs1jax` 만, server6 에는 환경 없음). 11-19 기준 GPU 6 장 전부 타 사용자 (petch) 점유였고, **사용자에 따르면 12/8 부터 사용 가능**. 12-07 현재 server4 ssh 시간 초과.
- ssh: `sed '1s/^\xEF\xBB\xBF//' ~/.ssh/config > /tmp/sshcfg; ssh -F /tmp/sshcfg server4` · `tmux has-session -t =이름` · GPU 1 장 규칙 · 30 분 이상 = tmux + ntfy + 진행 로그.
- 로컬: `PYTHONIOENCODING=utf-8`, `.venv` (py3.10, CPU torch, **JAX 0.6.2 CPU 도 있음**) · 대시보드 빌드 `py -3.14`.
- 커밋 규율: behavior (`science:`) 와 hygiene (`chore:/docs:/test:`) 분리, 과거 json 덮어쓰기 금지, 무효 산출물 격리.

## 8. 12-07 main 로컬 parity 실행 결과

(아래에 덧붙임)
- 12-07 15:25 main 이 로컬 CPU 에서 `tests/golden/fs1_jax_ref_e10.json` 생성 완료 (JAX 세션이 현재 코드 canonical_manifest 와 일치 확인). main 의 로컬 parity 실행은 JAX 세션 (newurp-5b) 과 중복이라 중단.
- JAX 세션 회신 (12-07): **11-19 에 이미 끝난 것** = 게이트 on step-exact parity (22 판: 발사 tick·막힌 tick 수·포획 일치, 술어 거짓 발사 0) · **평가 재현성 preflight 통과** (E8 a0/s20 정본 eval 2 회 episodes.jsonl 바이트 동일, 10월 생산본과도 같은 sha256) · 생산 smoke 일부 (전개 tick 6/4/3, env.tau == fsm.tau, 게이트 활성).
  **진행 중** = 기본 golden 재생성 → golden 비의존 parity·trainer·정본 게이트 9 종 → 게이트 on McNemar. **남은 것** = 처리량 off/robust (11-19 server4 측정분이 서버에 있음, 서버 복구 후 GPU 재측정). 생산은 main 신호 전까지 시작하지 않음.
- 12-07 사용자 결정: 주제변경 신청서 안 냄 (제목 유지). **E10 개정 검토 중** (H1 대조군 = 게이트 없는 학습 방어, H2 = 게이트 아래 경로 제한기 무력화 칸 추가; GPU 2 장 여부) — 사용자 승인 대기.
- **12-07 JAX parity green (로컬 CPU, x64)** — JAX 커밋 dece91e (게이트 미러 + parity), 병합 c15f540 (정본 9f69af2 v1.1). parity + trainer + 정본 게이트 50 passed.
  기본값 off: 재생성 golden 2700 판 라벨이 10-11 생성본과 판 단위 동일, McNemar max|z| 1.00. 게이트 on McNemar max|z| 1.41 < 3 (뒤집힘 최대 2).
  step-exact (술어 거짓 발사 0): 게이트 22 판 · 게이트×post_shot 13 판 · 게이트×inert 9 판. v1.1 전제 장면 재현 (기본 ROE = K_FIRST / post_shot·inert = NET_CAPTURE).
  생산 준비 (실행 안 함): BC 래퍼 `bc_variant_e10.py` (G/U/I 각 4 판 로컬 smoke OK), JAX train 칸 플래그 전달. 처리량은 로컬 CPU 잠정 측정 중 — GPU 수치는 서버 허락 후.
- **열린 설계 문제 (사용자 결정 대기)**: 레시피의 `--distill-fire` 는 finisher arm 채널을 판정 라벨로 증류한다 → 게이트 칸 (G·I) 에서 실제 발사 = "학습 arm = 1 ∧ 술어 참". 학습 arm 이 술어 참 tick 에 0 을 내면 그 발사는 요청조차 안 된다 (H1 에 불리한 교란). main 제안 = v1.2: 게이트 아래 FCS 가 r_fire 처럼 **arm 도 무시** (LOADED ∧ d ≤ 16 m 이면 항상 요청). U 칸은 그대로 (학습 arm + 학습 r_fire = 10월 레시피).
- **12-07 v1.2 결정 (사용자 승인)**: 게이트 칸에서 arm 도 무시 — manifest `03ba3bd93c2878f5`. 정본 FCS 수정 + `test_gate_ignores_arm_action`, 게이트 11 + FS1 회귀 49 green. JAX 는 FCS 미러 + 게이트 parity 재확인 필요.
- **12-07 JAX v1.2 parity green** — JAX 커밋 e8c8618 (FCS 미러 + 테스트 + golden 재생성), 병합 104197b (정본 800029a). parity + trainer + 정본 게이트 53 passed. 재생성 golden (기본·e10) 2700 판 라벨이 v1.1 기준값과 판 단위 동일, McNemar on max|z| 1.41 / off 1.00. step-exact 에 arm 0 행동열 추가, 술어 거짓 발사 0.
  처리량 잠정 (로컬 CPU 8 코어, G χ 0.13 세계, 8 iter; **GPU 아님**): 벽시계 robust/off = **0.89** (def 쪽 ×0.75, att 쪽 ×1.02) — 멈춤 조건 (< 0.5) 해당 없음. GPU 비율은 서버 허락 후 재측정. BC 래퍼 `bc_variant_e10.py` 준비 완료.
- **12-08 서버 복구 + 생산 착수 허락** — 연구실 서버 이전으로 IP 변경: server4 143.248.101.145 · server5 .146 · server6 .147 · server7 .151 · server8 .154 (server1·2·3 사용 불가). `~/.ssh/config` 는 옛 주소 (미수정) — main 이 scratchpad 의 임시 설정 `sshcfg_new` 로 접속 (server4·5·6 호스트 키 = 옛 기록과 동일, server4 데이터 무사, 정본 저장소는 ce1ffb3 시점).
  점유 (12-08): 빈 GPU 8 장 (server4 2 · server5 2 · server6 2 · server7 GPU1 · server8 GPU0; server7 GPU0·server8 GPU1 = mjhong ollama).
  **사용자 결정: server6 GPU 1 장으로 E10 생산 시작** (JAX 세션 실행; GPU1 사용, 작업 공간 /data1/hjhong/fs1jax — server6 에는 /data·우리 환경 없음, 환경 새로 구성). 정본 평가도 server6 CPU 에서 (server6 → server4 ssh 공개키 거부로 서버 간 전송 불가). **추가 GPU·다른 서버는 사용자 결재 사항.**
- **12-08 server6 생산 착수 (main 이 직접 — JAX 세션 종료 상태라)**: 작업 공간 = 공지된 계정 폴더 `/data1/hjhong/fs1jax/` (10월 E3·E3b 때 이미 쓰던 폴더, `.venv-jax` = server4 와 같은 41 패키지·jax 0.6.2 CUDA·torch 2.12.1 cpu·Python 3.10.12 그대로 있었음). E10 전용 = `code_e10/` (JAX ccba8f4 pin, 1714 파일 + REVISION) · `e10/` (산출·progress.log). 홈에는 uv 46 MB (server4 와 같은 sha256) + Python 77 MB 뿐.
  15:33 GPU1 parity (`tmux e10_pre`, `preflight.sh parity 1`) + BC 생성 (`tmux e10_bc`, CPU 12–15) 시작. 실행서 경로는 `export F=/data1/hjhong/fs1jax` 로 덮어씀. 다음: parity green → smoke → 처리량 (멈춤 < 0.5) → 작업자 3 (GPU1, CPU 0–3/4–7/8–11). 정본 평가는 server6 CPU 16–31 에서 같은 `.venv-jax` 로 (server6 → server4 키 없음).
- **12-08 16:15 E10 생산 시작 (server6 GPU1, 작업자 3 = tmux e10_w1–3, CPU 0–3/4–7/8–11; BC = e10_bc CPU 12–15)**.
  preflight: GPU1 parity 1 차 10 실패 → 원인 진단 (main): ① 기준값 비교 2 = 지문 안전장치 (정본 파일 해시 동일, 상수 2 개가 Windows↔Linux libm 마지막 자리 차이 ≤ 8.3e-16) → 10월 방식 가드형 진단으로 McNemar 실제 계산: 기본 max|z| 1.00 · E10 게이트 1.41 PASS (로컬 CPU 와 동일) ② 학습기 비교 8 = GPU TF32 행렬곱 반올림 → `JAX_DEFAULT_MATMUL_PRECISION=highest` 에서 8 개 전부 통과 (rollout_smoke[att] 만 실패 = 무작위 정책·120 tick 짧은 지평 smoke, 기본 정밀도에선 통과). 생산은 10월과 같은 GPU 기본 정밀도. 진단 로그 = `/data1/hjhong/fs1jax/e10/_preflight/1208_153322/`.
  smoke G·U·I rc 0 (칸 플래그 계약대로) · smoke config vs E8 a2/s20 (server4) = 허용 키만 다름 (레시피 동일) · 처리량 robust/off **0.97**.
  **정본 평가 준비 필요**: server6 에는 정본 git 저장소가 없고 code_e10 pin (ccba8f4) 에는 판독 도구 (9fa9fe7) 가 없다 → 첫 slot 완료 전에 server6 에 정본 저장소 (/data1/hjhong/l2/newURP) 를 두고 `.venv-jax` (torch 포함) 로 `run_fs1_e10_eval.sh` 를 돌릴 수 있게 경로를 맞출 것 (IN=/data1/hjhong/fs1jax/e10, CPU 16–31).
- **12-08 정본 평가 준비 완료 (server6)**: 정본 고정본 `/data1/hjhong/fs1jax/canon_e10` (f715e7e, git 아님 — server6 에 GitHub 인증 없음, 인증 정보는 옮기지 않음) + 평가 환경 `/data1/hjhong/fs1jax/.venv-eval` (server4 `.venv-l2` freeze 동일, torch 2.6.0 cpu). 평가 경로 smoke rc 0 (48 판 9 s). **평가 실행기 = tmux e10_eval** (HARVEST=0, CPU 16–31, WORKERS 12) — 산출물 `canon_e10/artifacts/fs1/e10/` 는 main 이 로컬로 가져와 커밋.
  학습 처리량 실측 (작업자 3 동시): 작업자당 ~19.5k sps → slot ≈ 2 h, **30 slot ≈ 20 h → 12/9 정오 전후 생산 완료 예상** (평가는 slot 마다 수 분).
