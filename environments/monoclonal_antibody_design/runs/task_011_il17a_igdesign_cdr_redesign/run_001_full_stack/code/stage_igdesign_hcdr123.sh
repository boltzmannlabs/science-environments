#!/bin/bash
# S_igdesign_hcdr123_gen: 1-shot + 100-sample IgDesign HCDR123 masked native
# reconstruction under the shared exclusive GPU lock.
# Guard: skip regeneration when outputs from the executed run already exist
# (receipts in logs/igdesign_hcdr123_*.log, 2026-11-24 14:48-14:49 UTC).
set -euo pipefail

TASK=/home/boltzmann10/new_agent_scienece_env/antibody_design/task_011_il17a_igdesign_cdr_redesign
PY=/home/boltzmann10/anaconda3/envs/igdesign/bin/python
LOCK=/home/boltzmann10/MONOCLONAL_SUBAGENT/shared_gpu_stage.lock
WRAP=$TASK/code/run_igdesign.py
OUT1=$TASK/results/raw/igdesign_hcdr123_1shot.csv
OUT2=$TASK/results/raw/igdesign_hcdr123_100.csv

report() { echo "[stage_hcdr123 $(date -u +%H:%M:%S)] $*"; }
mkdir -p "$TASK/results/raw" "$TASK/logs"

if [ -s "$OUT1" ] && [ -s "$OUT2" ]; then
  report "outputs already present from executed run; verifying instead of regenerating"
  python3 - "$OUT1" "$OUT2" <<'PY'
import csv, sys
for path, exp in ((sys.argv[1], 1), (sys.argv[2], 100)):
    rows = list(csv.DictReader(open(path)))
    assert len(rows) == exp, (path, len(rows))
    assert all(len(r["hcdr3"]) == 16 for r in rows)
    assert all(len(r["hcdr1"]) == 8 and len(r["hcdr2"]) == 8 for r in rows)
    print(f"verified {path}: {len(rows)} samples")
PY
  report "verification passed; preserving executed outputs"
  exit 0
fi

report "pre-lock GPU: $(nvidia-smi --query-gpu=memory.used,memory.total --format=csv,noheader)"
report "pre-lock RAM avail MB: $(free -m | awk '/^Mem:/{print $7}')"

exec 9>"$LOCK"
if ! flock -n 9; then
  report "GPU lock busy; waiting (no partial lock held)"
  flock 9
fi
report "GPU lock acquired"
report "post-lock GPU: $(nvidia-smi --query-gpu=memory.used,memory.total --format=csv,noheader)"
report "post-lock RAM avail MB: $(free -m | awk '/^Mem:/{print $7}')"
trap 'report "releasing GPU lock"; flock -u 9' EXIT

cd "$TASK"
env -u PYTHONPATH -u PYTHONHOME -u CONDA_DEFAULT_ENV -u CONDA_PREFIX -u CONDA_PROMPT_MODIFIER -u CONDA_SHLVL -u CONDA_PYTHON_EXE \
  "$PY" "$WRAP" --config "$TASK/code/hcdr123_1shot.yaml" 2>&1 | tee "$TASK/logs/igdesign_hcdr123_1shot.log"
env -u PYTHONPATH -u PYTHONHOME -u CONDA_DEFAULT_ENV -u CONDA_PREFIX -u CONDA_PROMPT_MODIFIER -u CONDA_SHLVL -u CONDA_PYTHON_EXE \
  "$PY" "$WRAP" --config "$TASK/code/hcdr123_100.yaml" 2>&1 | tee "$TASK/logs/igdesign_hcdr123_100.log"
report "done"
