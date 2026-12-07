"""Seal E10 = 발사 게이트 학습 방어 — docs/146 (v1.2). 칸·격자·생산·판정 규칙의 단일 원천.

    python scripts/fs1_e10_manifest.py     # 결과 보기 전 봉인 (artifacts/fs1/e10_manifest.json)

v1.1 질문 (신청서 가설의 시험 형태):
  H1 — 포획 가능성 (보장 판정) 으로 발사를 정하는 학습 방어가, 학습한 발사 거리로 쏘는 학습 방어보다 그물 포획이 많은가.
  H2 — 게이트 아래에서 경로 제한기가 있을 때가 무력화했을 때보다 그물 포획이 많은가.
  (+ 수준) — 게이트 학습 방어가 낮은 χ 에서 문턱 이상으로 열리는가.
모든 비교 상대 = 각 방어 전용으로 적응한 레드팀 (det, 3e7).
"""
from __future__ import annotations

import hashlib
import json
import math
import pathlib
import statistics
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from fs1_e1_manifest import RHO_B, TAU0, _deploy_ticks  # noqa: E402

ROOT = pathlib.Path(__file__).resolve().parents[1]
MANIFEST = ROOT / "artifacts" / "fs1" / "e10_manifest.json"

TS = [1.0, 0.6666666667, 0.5]                      # τ = 0.30 / 0.20 / 0.15 s — 정확히 6 / 4 / 3 tick (E8 관례, 반올림 없음)
POINTS = [{"name": f"g{i}", "tau_scale": ts, "tau": round(TAU0 * ts, 6), "deploy_ticks": _deploy_ticks(TAU0 * ts),
           "chi": round(ts ** 2 / RHO_B, 4), "theta_scale": 1.0, "aim": "cv", "mu": 0.35}
          for i, ts in enumerate(TS)]
ROE = "post_shot"                                  # v1.1: 전 칸 공통 — limiter 는 첫 발사 전 kinetic 금지 (E7-c 손잡이)
ARMS = {                                           # 칸 → 세계 플래그·점·레드팀 seed 대역
    "G": {"fire_gate": "robust", "limiter_inert": False, "points": ["g0", "g1", "g2"], "jseed": 335000,
          "role": "gated learned defense (judgment for level, H1, H2)"},
    "U": {"fire_gate": "off", "limiter_inert": False, "points": ["g1", "g2"], "jseed": 336000,
          "role": "ungated learned defense = learned fire distance (H1 control)"},
    "I": {"fire_gate": "robust", "limiter_inert": True, "points": ["g2"], "jseed": 337000,
          "role": "gated learned defense with inert limiters (H2 control)"},
}
SEEDS = [40, 41, 42, 43, 44]
N = 240
SEED0, STRIDE = 380000, 1000                       # 평가 seed: 380000 + idx*1000 — 같은 점이면 칸끼리 같은 평가 seed (공통 난수)
BUDGET, SNAPSHOTS = 3e7, (1e7, 2e7)
THR_OPEN, NEED_OPEN = 29, 3                        # 문턱 29/240 = 기존 등록값 승계 (docs/126·129), seed 5 중 3
MARGIN = 13                                        # 2·√2·4.56 = 12.9 (R0 반복성: 정합 det 평가 1 회의 이항 SD 4.56/240 @ 23/240)
NEED_PAIR = 4                                      # H1·H2: seed 짝 차이 5 중 4 이상 양수
BUDGET_D = 4                                       # R1 (docs/138) 규칙 승계: 중앙값 ≥ 4 ∧ 2/3 이상 양수 → UNDERTRAINED


def slots():
    return [(a, p, s) for a, spec in ARMS.items() for p in spec["points"] for s in SEEDS]


def _pair(net, a, b, p):
    d = [net[a][p][s] - net[b][p][s] for s in SEEDS]
    return d, statistics.median(d), sum(x > 0 for x in d)


def verdict(net: dict, net_1e7: dict) -> dict:
    """net[arm][point][seed] = 각 방어 전용 det 레드팀 3e7 상대 그물 포획 수 /240 (learned_det).
    net_1e7 = 같은 레드팀의 1e7 스냅샷 상대. 판정 3 개 (수준·H1·H2) + 예산 조건 라벨. 라벨의 뜻은 docs/146 §4."""
    low = POINTS[-1]["name"]
    n_open = sum(net["G"][low][s] >= THR_OPEN for s in SEEDS)
    lvl = "GATE_OPENS" if n_open >= NEED_OPEN else "GATE_NULL"
    d1, m1, p1 = _pair(net, "G", "U", low)
    h1 = "VIABILITY_GATE_HELPS" if (m1 >= MARGIN and p1 >= NEED_PAIR) else "H1_NOT_SUPPORTED"
    d2, m2, p2 = _pair(net, "G", "I", low)
    h2 = "LIMITERS_HELP_UNDER_GATE" if (m2 >= MARGIN and p2 >= NEED_PAIR) else "H2_NOT_SUPPORTED"
    db = [net_1e7[a][p][s] - net[a][p][s] for a, p, s in slots()]
    dm, pos = statistics.median(db), sum(x > 0 for x in db)
    bud = ("BUDGET_UNDERTRAINED" if (dm >= BUDGET_D and pos >= math.ceil(2 * len(db) / 3)) else
           "BUDGET_CONVERGED" if abs(dm) < BUDGET_D else "BUDGET_MIXED")
    med_g = {p: statistics.median(net["G"][p][s] for s in SEEDS) for p in ARMS["G"]["points"]}
    mono = all(med_g[a] <= med_g[b] for a, b in zip(ARMS["G"]["points"], ARMS["G"]["points"][1:]))
    mid = POINTS[1]["name"]
    return {"P-E10a": {"point": low, "n_open": n_open, "verdict": lvl},
            "P-E10h1": {"point": low, "diffs": d1, "median": m1, "n_positive": p1, "verdict": h1},
            "P-E10h2": {"point": low, "diffs": d2, "median": m2, "n_positive": p2, "verdict": h2},
            "budget": {"d_median": dm, "n_positive": pos, "n": len(db), "verdict": bud},
            "report": {"median_G": med_g, "order_G_monotone": mono,
                       "order_G_end_gap": med_g[low] - med_g[POINTS[0]["name"]],
                       "h1_at_mid": _pair(net, "G", "U", mid)[1]}}


def build() -> dict:
    body = {
        "schema": "fs1-e10-manifest-v1.2",
        "status": ("v1 sealed 2026-11-19 (aadc712e38a8199e). AMENDED v1.1 2026-12-07 BEFORE any E10 production or "
                   "result (none exists): user approval 2026-12-07 ('assume we get positive results — go'). Purpose: "
                   "turn E10 into the test form of the two URP application hypotheses. Changes: (1) arm U = ungated "
                   "learned defense (H1 control, chi 0.231 / 0.13) and arm I = gated defense with inert limiters (H2 "
                   "control, chi 0.13) added; (2) limiter ROE = post_shot in all arms — a pre-seal canonical check showed "
                   "armed limiters kinetically kill a straight-in attacker before the gated shot (HARD_KILL), which "
                   "would bias the net-capture comparison against limiters; post_shot also matches the judge, which "
                   "counts limiter kill radii as blocking escapes DURING deployment (limiters are released at the "
                   "first fire); (3) judgments rebuilt to three (level, H1, H2) + budget condition label; the former "
                   "order judgment is demoted to report. NOT BLIND: E7-b episode records re-tabulated before v1 seal; "
                   "E7-b coop readouts show limiter-dependent robust ticks n_C = 0 in all ungated slots (seen before "
                   "this amendment). AMENDED v1.2 2026-12-07, still before any production or result: under the gate "
                   "the FCS also ignores the finisher arm action (user approval 2026-12-07 'go with your "
                   "recommendation'). Reason (JAX session observation, confirmed in code): the recipe's --distill-fire "
                   "trains the arm head on judge labels, so in gated arms the real fire condition was 'learned arm = 1 "
                   "AND predicate true' — a learned arm of 0 on a predicate-true tick removed the request, a confound "
                   "against H1. With a free blocked request and a single attacker there is no reason to hold fire. "
                   "Arms G and I = learned positioning + analytic firing; arm U unchanged (learned arm + learned fire "
                   "distance = the October recipe)"),
        "question": ("H1: does firing on the capture predicate (viability) beat a learned fire distance? H2: under the "
                     "gate, do path limiters raise net capture? level: does the gated defense open at low chi? — each "
                     "against its own adapted det red team at 3e7"),
        "world_change": {"flag": "FS1Spec.fire_gate = 'robust' (default 'off' is bit-identical to the current world)",
                         "semantics": ("in LOADED a fire request is honoured only on a tick where the capture predicate "
                                       "(v_shot_worst >= 1 and not boxed_in — the same predicate that freezes capture "
                                       "at the fire event, shepherd/env.py) is true; a blocked request consumes no "
                                       "shot, no waste, no fire cost. Hence fire == capture by construction. Under the gate "
                                       "the FCS ignores the r_fire AND arm actions (v1.2) and requests fire whenever LOADED "
                                       "and d <= 16 m (the measurement window). Learning decides station and "
                                       "acceleration; the analytic gate decides the fire instant. The recipe keeps "
                                       "--distill-fire in every arm (identical recipe); in G and I the arm head is "
                                       "trained but unused by the FCS"),
                         "limiter_roe": ("post_shot (FS1Spec.limiter_roe, E7-c): limiter arm channel forced to 0 and "
                                         "contact kinetic off until the first fire; afterwards as before"),
                         "limiter_inert": "arm I only: physics kill radius 0 (no kinetic, no escape blocking in the judge)",
                         "applies_to": "BC data collection, co-training, exploiter training, evaluation — all stages, per arm",
                         "canonical_tests": "tests/test_fs1_e10_gate.py",
                         "jax": "gate parity done 11-19 (step-exact 22 eps); gate x post_shot and gate x inert parity before production"},
        "points": POINTS, "arms": ARMS, "seeds": SEEDS, "limiter_roe": ROE,
        "held_fixed": "mu 0.35, nu 1.0, theta, R_max, V, a_att (20.45), recipe, ROE; tau (deploy ticks 6/4/3) and arm flags vary",
        "production": {"per slot": ("NEW BC in the arm's world -> E8 recipe (arm C-1 recipe, 1.1e8) -> det exploiter 3e7 "
                                    "with snapshots at 1e7 and 2e7 (jseed = arm band + idx*100 + seed); no sto exploiter"),
                       "slots": len(slots()), "by_arm": {a: len(s["points"]) * len(SEEDS) for a, s in ARMS.items()},
                       "code": "E8 production pin + fire_gate knob + limiter_roe / limiter_inert (E7-c) — JAX confirms pin and parity",
                       "smoke": ("per point: env.tau == fsm.tau, realized deploy ticks 6/4/3; gated arms: no fire event with "
                                 "a false predicate; post_shot: no limiter kinetic before first fire; throughput measured "
                                 "before launch"),
                       "server": "no server use until the user explicitly allows it (user 2026-12-07, servers being moved)"},
        "evaluation": {"n": N, "seed0": SEED0, "stride": STRIDE, "env_seed": 0,
                       "defenders": ["learned_det (judgment, vs its det exploiter 3e7)", "learned_sto (report)"],
                       "exploiters": "3e7 (judgment) + 1e7, 2e7 snapshots (budget curve)",
                       "cli": ("--tau-scale per point --fire-gate <arm> [--limiter-inert for I] --limiter-roe post_shot "
                               "--mu 0.35 --nu 1.0 --stack r4p --coop-window --env-seed 0"),
                       "preflight": "the same slot evaluated twice gives identical episodes.jsonl (passed 11-19 on E8 a0/s20)"},
        "rule": {"metric": "net = NET_CAPTURE + CAPTURE_WITH_CONTACT (learned_det vs its own det exploiter at 3e7), slot level",
                 "P-E10a level": (f"arm G at chi {POINTS[-1]['chi']}: >= {NEED_OPEN} of {len(SEEDS)} seeds with net >= "
                                  f"{THR_OPEN} -> GATE_OPENS, else GATE_NULL"),
                 "P-E10h1": (f"chi {POINTS[-1]['chi']}: d_s = net(G, s) - net(U, s) over the 5 seed indices; median >= "
                             f"{MARGIN} and >= {NEED_PAIR} positive -> VIABILITY_GATE_HELPS, else H1_NOT_SUPPORTED"),
                 "P-E10h2": (f"chi {POINTS[-1]['chi']}: d_s = net(G, s) - net(I, s); median >= {MARGIN} and >= "
                             f"{NEED_PAIR} positive -> LIMITERS_HELP_UNDER_GATE, else H2_NOT_SUPPORTED"),
                 "budget (condition label)": (f"d = net(1e7 snapshot) - net(3e7) over all {len(slots())} slots: median >= "
                                              f"{BUDGET_D} and >= 2/3 positive -> BUDGET_UNDERTRAINED; |median| < {BUDGET_D} "
                                              "-> BUDGET_CONVERGED (budget effect < 4/240, not a convergence proof); else "
                                              "BUDGET_MIXED. Attached to every claim"),
                 "pairing": ("seed index s pairs arms only through the same seed number and common evaluation seeds; "
                             "the defenses are trained independently. The sign count (4 of 5) is the guard"),
                 "prediction": ("GATE_OPENS; VIABILITY_GATE_HELPS (basis: ungated defenses wasted most robust ticks in E7-b, "
                                "28-56% of episodes had one vs 5-11% captures; risk: red teams re-adapt to the gate); "
                                "H2: the judge geometry predicts limiters enlarge the guaranteed set, but every ungated E7-b "
                                "slot had zero limiter-dependent robust ticks -> H2_NOT_SUPPORTED is the more likely outcome "
                                "(registered honestly). Not blind"),
                 "report": ["G across chi (median, order, end gap)", "H1 difference at chi 0.231",
                            "share of episodes with a robust tick per arm", "defended (all outcomes)", "penetration",
                            "budget curve 1e7/2e7/3e7", "learned_sto", "station statistics; U-arm learned fire distance and arm"]},
        "label_meaning": {
            "VIABILITY_GATE_HELPS": ("in this world at chi 0.13, against matched 3e7 red teams, the gated learned defense "
                                     "out-captures the ungated learned defense by >= 13/240 median with >= 4/5 seeds — "
                                     "not a general claim about viability-based decisions"),
            "LIMITERS_HELP_UNDER_GATE": ("same conditions, limiters (post-shot ROE) vs inert limiters — not 'cooperation' "
                                         "(retired vocabulary): limiter-control contribution to the gated net capture"),
            "GATE_OPENS": "level >= 29/240 in >= 3/5 seeds at chi 0.13 — a reach level under this red-team budget, not a ceiling"},
        "consequence": {
            "H1 + H2 supported": ("application narrative restored: distance-based learned defense collapses against an "
                                  "adaptive evader, viability-based firing opens it, path limiters contribute under the gate; "
                                  "win-rate table chi x defense (budget labels)"),
            "H1 supported, H2 not": ("viability-based firing is the lever; role separation shows no added effect even under "
                                     "the gate (scoped) -> forcing remains the open problem"),
            "H1 not supported": ("the exploratory 'firing decision is the bottleneck' reading fails under re-adaptation: the "
                                 "red team routes around the guaranteed set -> forcing is the bottleneck"),
            "BUDGET_UNDERTRAINED": "every number is an upper estimate ('<='); claims are budget-conditional"},
        "invalid_if": ["any fire event with rob_fire false in arms G or I (gate violation)",
                       "limiter kinetic before the first fire (ROE violation)",
                       "fired but capture unresolved (except episode end / finisher loss)",
                       "budget / completion / paired / manifest / arm-flag mismatch", "evaluation preflight not reproducible"],
        "power_memo": ("E7-b seed scatter of the ungated ceiling is large (e.g. 41 / 7 / 19); median of 5 paired "
                       "differences with a 4/5 sign guard; single matched evaluation binomial SD 3.4-4.6/240 (R0); "
                       "margin 13 = 2*sqrt(2)*4.56"),
        "limits": ["the gate is an oracle-type judge (true state, known attacker max acceleration); the deployable "
                   "version narrows the fire condition by the conservative fold chi_eff (E9) — outside this contract",
                   "zero reaction margin (same-tick fire)", "point-mass 3DOF", "red-team budget conditional",
                   "three chi points; H1 / H2 judged at chi 0.13 only", "defense acceleration ratio fixed at 0.35",
                   "post-shot ROE in all arms (kinetic-first defenses not represented)"],
        "pre_seal_checks": ["label semantics unit tests tests/test_fs1_e10_gate.py::test_e10_label_semantics*",
                            "gate semantics tests (default bit-identical, blocked request consumes nothing, fire only "
                            "on predicate, r_fire and arm actions ignored under the gate)",
                            "canonical check 2026-12-07: gate x post_shot -> net capture with limiters armed after the shot; "
                            "gate x inert -> kill radius 0, net capture", "deploy ticks exact (assert)"],
        "not_evidence_for": ["pooling with E7-b / R1 / E8", "deployable fire control", "world ceiling", "blind prediction",
                             "cooperation (retired vocabulary)"],
    }
    raw = json.dumps(body, sort_keys=True, separators=(",", ":"))
    return {**body, "manifest_hash": hashlib.sha256(raw.encode()).hexdigest()[:16]}


def load() -> dict:
    data = json.loads(MANIFEST.read_text(encoding="utf-8"))
    if data != build():
        raise ValueError(f"E10 manifest drift: {MANIFEST}")
    return data


if __name__ == "__main__":
    for p in POINTS:
        assert abs(p["tau"] / 0.05 - round(p["tau"] / 0.05)) < 1e-6 and p["deploy_ticks"] == round(p["tau"] / 0.05), p
        print(p)
    print({a: len(s["points"]) * len(SEEDS) for a, s in ARMS.items()}, "total", len(slots()))
    MANIFEST.write_text(json.dumps(build(), indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(MANIFEST, build()["manifest_hash"])
