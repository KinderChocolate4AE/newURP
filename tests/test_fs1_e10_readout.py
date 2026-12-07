"""E10 판독 도구 (scripts/fs1_e10_readout.py): 합성 평가 디렉터리로 완료·부분·무효 경로와 판정 배선을 확인."""
import json
import pathlib
import sys

import pytest

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / "scripts"))
import fs1_e10_manifest as M  # noqa: E402
import fs1_e10_readout as R  # noqa: E402


def _write_slot(root, arm, point, seed, net_b3, net_1e7, *, violate=None, h=None):
    d = root / arm / point / f"s{seed}" / "eval"
    d.mkdir(parents=True)
    (d / "summary.json").write_text(json.dumps({"meta": {"manifest": h or M.load()["manifest_hash"]}}), encoding="utf-8")
    rows = []
    for grp, k in (("ex_b3", net_b3), ("ex_at1e7", net_1e7), ("ex_at2e7", net_b3)):
        for dfd in ("learned_det", "learned_sto"):
            for i in range(M.N):
                cap = i < k
                rows.append({"defender": dfd, "group": grp, "seed": i, "label": "NET_CAPTURE" if cap else "PENETRATED",
                             "n_fire": int(cap), "rob_fire": True if cap else None, "n_rob": int(cap),
                             "kill_phase": None})
    if violate == "gate":
        rows[0].update(label="PENETRATED", n_fire=1, rob_fire=False)
    if violate == "roe":
        rows[0].update(label="K_FIRST", kill_phase="pre_shot")
    (d / "episodes.jsonl").write_text("\n".join(json.dumps(r) for r in rows), encoding="utf-8")
    (d / "done").touch()


def _fill(root, slots, g2=(40, 20, 15), other=10, d1e7=0):
    """g2 = 최저 χ 점의 (G, U, I) 포획 수. 나머지 점은 other."""
    low = M.POINTS[-1]["name"]
    for a, p, s in slots:
        v = dict(zip("GUI", g2))[a] if p == low else other
        _write_slot(root, a, p, s, v, v + d1e7)


def test_order_puts_lowest_chi_judgment_slots_first():
    o = R.slot_order()
    low = M.POINTS[-1]["name"]
    assert len(o) == 30 and all(p == low for _, p, _ in o[:15]) and o[-1][:2] == ("G", M.POINTS[0]["name"])
    assert {a for a, _, _ in o[:15]} == {"G", "U", "I"}


def test_complete_readout_calls_manifest_verdict(tmp_path):
    _fill(tmp_path, R.slot_order(), g2=(40, 20, 15), d1e7=6)
    out = R.readout(tmp_path)
    assert out["status"] == "COMPLETE" and out["n_slots_done"] == 30
    v = out["verdict"]
    assert v["P-E10a"]["verdict"] == "GATE_OPENS"
    assert v["P-E10h1"]["verdict"] == "VIABILITY_GATE_HELPS" and v["P-E10h1"]["median"] == 20
    assert v["P-E10h2"]["verdict"] == "LIMITERS_HELP_UNDER_GATE" and v["P-E10h2"]["median"] == 25
    assert v["budget"]["verdict"] == "BUDGET_UNDERTRAINED"               # 1e7 스냅샷이 전부 +6


def test_partial_readout_gives_only_lowest_chi_judgments(tmp_path):
    _fill(tmp_path, R.slot_order()[:15], g2=(40, 30, 38))
    out = R.readout(tmp_path)
    assert out["status"].startswith("PARTIAL") and len(out["missing"]) == 15
    assert set(out["verdict"]) == {"P-E10a", "P-E10h1", "P-E10h2"}
    assert out["verdict"]["P-E10h1"]["verdict"] == "H1_NOT_SUPPORTED"   # 차이 10 < 13
    assert out["verdict"]["P-E10h2"]["verdict"] == "H2_NOT_SUPPORTED"   # 차이 2


def test_incomplete_when_judgment_slots_missing(tmp_path):
    _fill(tmp_path, R.slot_order()[:14])
    out = R.readout(tmp_path)
    assert out["status"].startswith("INCOMPLETE") and "verdict" not in out


@pytest.mark.parametrize("kind", ["gate", "roe"])
def test_violations_void_the_readout(tmp_path, kind):
    slots = R.slot_order()
    _fill(tmp_path, slots[1:])
    a, p, s = slots[0]                                                     # G 칸 (게이트) 의 한 slot 에 위반 주입
    _write_slot(tmp_path, a, p, s, 40, 40, violate=kind)
    out = R.readout(tmp_path)
    assert out["status"].startswith("VOID") and f"{a}/{p}/s{s}" in out["invalid_slots"] and "verdict" not in out


def test_ungated_arm_fire_without_predicate_is_not_a_violation(tmp_path):
    """U 칸은 게이트가 없으므로 술어 거짓 발사가 정상 (그게 비교 대상)."""
    slots = R.slot_order()
    u = next(x for x in slots if x[0] == "U")
    _fill(tmp_path, [x for x in slots if x != u])
    _write_slot(tmp_path, *u, 20, 20, violate="gate")
    assert not R.readout(tmp_path)["invalid_slots"]


def test_manifest_mismatch_raises(tmp_path):
    a, p, s = R.slot_order()[0]
    _write_slot(tmp_path, a, p, s, 1, 1, h="deadbeefdeadbeef")
    with pytest.raises(ValueError, match="manifest mismatch"):
        R.readout(tmp_path)
