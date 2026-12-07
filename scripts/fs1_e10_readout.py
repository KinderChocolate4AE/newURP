"""E10 발사 게이트 판독 (docs/146 v1.2, manifest fs1_e10_manifest). 판정 규칙은 manifest 의 verdict 만 쓴다.

    python scripts/fs1_e10_readout.py --root artifacts/fs1/e10            # 판독 (부분 수확이면 계산 가능한 것만)
    python scripts/fs1_e10_readout.py --order                              # 생산·평가 우선순위 (칸 점 seed 평가seed)

평가 경로: <root>/<arm>/<point>/s<seed>/eval/{summary.json, episodes.jsonl} — 한 번의 정본 eval 에 레드팀 셋을
--exploiter b3=… at1e7=… at2e7=… 로 넣으므로 그룹 이름은 ex_b3 (판정) / ex_at1e7 (예산) / ex_at2e7 (보고).
"""
from __future__ import annotations

import argparse
import json
import pathlib
import statistics
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import fs1_e10_manifest as M  # noqa: E402

NET = ("NET_CAPTURE", "CAPTURE_WITH_CONTACT")
GROUPS = {"judge": "ex_b3", "budget": "ex_at1e7", "report": "ex_at2e7"}
JUDGE_DEF = "learned_det"


def slot_order():
    """판정이 전부 최저 χ 점이므로 그 점의 G·U·I 를 먼저, 그다음 가운데 점, 마지막 기준 그물 (운영 순서 — 판정 무관)."""
    names = [p["name"] for p in M.POINTS]
    out = []
    for p in reversed(names):
        for a in ("G", "U", "I"):
            if p in M.ARMS[a]["points"]:
                out += [(a, p, s) for s in M.SEEDS]
    assert sorted(out) == sorted(M.slots())
    return out


def eval_seed(point):
    return M.SEED0 + [p["name"] for p in M.POINTS].index(point) * M.STRIDE


def read_slot(d: pathlib.Path, h: str, arm: str) -> dict:
    """한 slot 의 eval → 그룹별 집계 + 무효 검사 (게이트 위반 · 첫 발사 전 kinetic)."""
    sm = json.loads((d / "summary.json").read_text(encoding="utf-8"))
    if sm["meta"].get("manifest") != h:
        raise ValueError(f"manifest mismatch {d}: {sm['meta'].get('manifest')} != {h}")
    cells, bad = {}, []
    gated = M.ARMS[arm]["fire_gate"] == "robust"
    for line in (d / "episodes.jsonl").read_text(encoding="utf-8").splitlines():
        e = json.loads(line)
        c = cells.setdefault(f"{e['defender']}|{e['group']}", {"n": 0, "net": 0, "defended": 0, "penetrated": 0,
                                                                 "fired": 0, "rob_tick_eps": 0})
        c["n"] += 1
        c["net"] += e["label"] in NET
        c["penetrated"] += e["label"] == "PENETRATED"
        c["defended"] += e["label"] not in ("PENETRATED", "TRUNCATED")
        c["fired"] += e["n_fire"] > 0
        c["rob_tick_eps"] += (e.get("n_rob") or 0) > 0
        if gated and e["n_fire"] > 0 and e.get("rob_fire") is False:
            bad.append(f"gate violation {e['defender']}|{e['group']} seed {e['seed']}")
        if e.get("kill_phase") == "pre_shot":
            bad.append(f"ROE violation (pre-shot kinetic) {e['defender']}|{e['group']} seed {e['seed']}")
    return {"cells": cells, "invalid": bad}


def net_of(slot, group):
    c = slot["cells"].get(f"{JUDGE_DEF}|{group}")
    if c is None or c["n"] != M.N:
        raise ValueError(f"{JUDGE_DEF}|{group}: {None if c is None else c['n']} episodes, need {M.N}")
    return c["net"]


def readout(root: pathlib.Path) -> dict:
    h = M.load()["manifest_hash"]
    slots, missing, invalid = {}, [], {}
    for a, p, s in slot_order():
        d = root / a / p / f"s{s}" / "eval"
        if not (d / "done").exists():
            missing.append(f"{a}/{p}/s{s}")
            continue
        r = read_slot(d, h, a)
        slots[(a, p, s)] = r
        if r["invalid"]:
            invalid[f"{a}/{p}/s{s}"] = r["invalid"][:5] + ([f"... +{len(r['invalid']) - 5}"] if len(r["invalid"]) > 5 else [])
    out = {"manifest_hash": h, "n_slots_done": len(slots), "missing": missing, "invalid_slots": invalid}
    if invalid:
        out["status"] = "VOID_SLOTS_PRESENT — quarantine and rerun these slots before any verdict"
        return out
    low = M.POINTS[-1]["name"]
    need_judg = [(a, low, s) for a in ("G", "U", "I") for s in M.SEEDS]
    net = {a: {p: {} for p in M.ARMS[a]["points"]} for a in M.ARMS}
    net1 = {a: {p: {} for p in M.ARMS[a]["points"]} for a in M.ARMS}
    for (a, p, s), r in slots.items():
        net[a][p][s] = net_of(r, GROUPS["judge"])
        net1[a][p][s] = net_of(r, GROUPS["budget"])
    if all(k in slots for k in need_judg) and len(slots) == len(M.slots()):
        out["status"] = "COMPLETE"
        out["verdict"] = M.verdict(net, net1)
    elif all(k in slots for k in need_judg):
        out["status"] = "PARTIAL — judgments at lowest chi computable; budget label and report wait for all 30 slots"
        # 판정 3 개는 최저 χ 점만 쓴다 → 아직 없는 점은 자리채움 0 으로 verdict 를 부르고 그 3 개만 내보낸다
        fill = lambda d: {a: {p: (d[a][p] if len(d[a][p]) == len(M.SEEDS) else dict.fromkeys(M.SEEDS, 0))
                              for p in d[a]} for a in d}
        v = M.verdict(fill(net), fill(net1))
        out["verdict"] = {k: v[k] for k in ("P-E10a", "P-E10h1", "P-E10h2")}
    else:
        out["status"] = "INCOMPLETE — judgment slots at lowest chi not all done"
    out["net_judge"] = {a: {p: dict(sorted(d.items())) for p, d in pts.items()} for a, pts in net.items()}
    out["net_at1e7"] = {a: {p: dict(sorted(d.items())) for p, d in pts.items()} for a, pts in net1.items()}
    out["report"] = {f"{a}/{p}/s{s}": {k: c for k, c in r["cells"].items()} for (a, p, s), r in slots.items()}
    return out


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--root", default="artifacts/fs1/e10")
    ap.add_argument("--order", action="store_true", help="생산·평가 우선순위 출력 (칸 점 tau_scale seed 평가seed)")
    a = ap.parse_args()
    if a.order:
        tau = {p["name"]: p["tau_scale"] for p in M.POINTS}
        for arm, p, s in slot_order():
            print(arm, p, tau[p], s, eval_seed(p), M.ARMS[arm]["fire_gate"], int(M.ARMS[arm]["limiter_inert"]))
        return
    root = pathlib.Path(a.root)
    out = readout(root)
    (root / "readout.json").write_text(json.dumps(out, indent=2), encoding="utf-8")
    print(json.dumps({k: out[k] for k in ("manifest_hash", "status", "n_slots_done", "missing", "invalid_slots")
                      if k in out}, indent=1, ensure_ascii=False))
    for k, v in out.get("verdict", {}).items():
        print(k, json.dumps(v))


if __name__ == "__main__":
    main()
