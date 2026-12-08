#!/usr/bin/env bash
# E10 발사 게이트 평가 (server4 CPU, manifest fs1_e10_manifest v1.2, docs/146). ⛔ 사용자 서버 허락 후에만 실행.
# 생산 경로 (JAX 실행서와 합의): $IN/<arm>/<point>/s<seed>/{ckpt.pt, log.jsonl, judge_exploiter/{b3,b3_at1e7,b3_at2e7}/ckpt.pt, judge_exploiter/done}
# 순서 = scripts/fs1_e10_readout.py --order (최저 χ 의 G·U·I 먼저). 한 slot 의 eval 에 레드팀 셋 → 그룹 ex_b3 / ex_at1e7 / ex_at2e7.
#   tmux new -d -s e10_eval 'cd <repo> && source .venv-l2/bin/activate && IN=/data/hjhong/fs1jax/e10 bash scripts/run_fs1_e10_eval.sh'
main() {
  set -euo pipefail
  cd "$(dirname "$0")/.."
  export OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1
  IN=${IN:?IN required}
  WORKERS=${WORKERS:-6}
  OUT=artifacts/fs1/e10
  notify() { python -c "from shepherd.notify import ntfy; ntfy('$1', title='e10')" || true; }
  HARVEST=${HARVEST:-1}   # 0 = git 단계 생략 (server6: GitHub 인증 없음 → 산출물은 main 이 로컬로 가져와 커밋)
  [ "$HARVEST" = 1 ] && { flock /tmp/fs1_git.lock git pull -q --rebase origin feat/scale-up-v2 || true; }
  H=$(python -c "import sys; sys.path.insert(0, 'scripts'); from fs1_e10_manifest import load; print(load()['manifest_hash'])")
  ROE=$(python -c "import sys; sys.path.insert(0, 'scripts'); from fs1_e10_manifest import ROE; print(ROE)")
  N=$(python -c "import sys; sys.path.insert(0, 'scripts'); from fs1_e10_manifest import N; print(N)")
  ROWS=$(python scripts/fs1_e10_readout.py --order)
  while true; do
    left=0
    while read -r ARM PT TAU S SEED GATE INERT; do
      D="$OUT/$ARM/$PT/s$S"; SRC="$IN/$ARM/$PT/s$S"; E="$D/eval"; X="$SRC/judge_exploiter"
      [ -f "$E/done" ] && continue
      left=$((left + 1))
      [ -f "$X/done" ] || continue
      mkdir -p "$D/judge_exploiter" "$E"
      cp "$SRC/log.jsonl" "$D/"; cp "$X"/*/log.jsonl "$D/judge_exploiter/" 2>/dev/null || true
      EXTRA=""; [ "$INERT" = 1 ] && EXTRA="--limiter-inert"
      if ! python -u -m shepherd.fs1.eval run --ckpt "$SRC/ckpt.pt" --out "$E" --workers "$WORKERS" --episodes "$N" \
          --seed "$SEED" --mu 0.35 --nu 1.0 --stack r4p --tau-scale "$TAU" --theta-scale 1.0 --aim cv \
          --fire-gate "$GATE" --limiter-roe "$ROE" $EXTRA --coop-window --env-seed 0 --manifest "$H" --ladder nominal \
          --defenders learned_det learned_sto --groups none --traj 2 \
          --exploiter "b3=$X/b3/ckpt.pt" "at1e7=$X/b3_at1e7/ckpt.pt" "at2e7=$X/b3_at2e7/ckpt.pt" > "$E/eval.log" 2>&1; then
        notify "E10 eval $ARM $PT s$S failed - retry next pass"; continue
      fi
      touch "$E/done"
      python scripts/fs1_e10_readout.py --root "$OUT" > "$OUT/readout.log" 2>&1 || true   # 부분 판독 (VOID 조기 발견용)
    done <<< "$ROWS"
    [ "$left" -eq 0 ] && break
    sleep 600
  done
  python scripts/fs1_e10_readout.py --root "$OUT" > "$OUT/readout.log" 2>&1
  if [ "$HARVEST" = 1 ]; then
    flock /tmp/fs1_git.lock bash -c "git add '$OUT' && git commit -m 'science(fs1): harvest E10 gated-fire evaluation (manifest $H)' \
        -m 'Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>' && git pull --rebase origin feat/scale-up-v2 && git push origin feat/scale-up-v2"
    notify "E10 eval pushed"
  else
    notify "E10 eval done (HARVEST=0) - main fetches artifacts"
  fi
}
main "$@"; exit
