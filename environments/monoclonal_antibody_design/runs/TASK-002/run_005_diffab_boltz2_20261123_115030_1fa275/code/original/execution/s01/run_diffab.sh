#!/bin/bash
# S01R: local DiffAb codesign_multicdrs on the placed parent complex, under the
# shared heavy-GPU stage lock (bounded stage: single 16-sample run, then release).
set -euo pipefail
TASK_ROOT="/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task2_subagent"
REPO="/home/boltzmann10/Dileep_kumar/Rabies/design_setup/tool_repos/diffab"
PY="/home/boltzmann10/anaconda3/envs/diffab/bin/python"
LOCK="/home/boltzmann10/MONOCLONAL_SUBAGENT/shared_gpu_stage.lock"
OUT="$TASK_ROOT/execution/S01R/out"
LOG="$TASK_ROOT/execution/S01R/diffab_run.log"
mkdir -p "$OUT"

# --- acquire shared GPU stage lock (bounded; auto-released at script exit) ---
exec 9>"$LOCK"
if ! flock -w 3600 9; then echo "ERROR: could not acquire GPU stage lock within 1h" >&2; exit 3; fi
echo "[lock acquired $(date -u +%FT%TZ)] GPU before: $(nvidia-smi --query-gpu=memory.used --format=csv,noheader)"

# clean PYTHONPATH/PYTHONHOME pollution (execution-procedure qualification rule)
unset PYTHONPATH PYTHONHOME

cd "$REPO"
"$PY" design_pdb.py "$TASK_ROOT/execution/S00/placed_complex_framework.pdb" \
  --heavy H --light L \
  --config "$TASK_ROOT/execution/S01/t2_pdl1_multicdrs.yml" \
  --out_root "$OUT/diffab_out" \
  --device cuda --batch_size 8 \
  --seed 20261123 > "$LOG" 2>&1
RC=$?
echo "[diffab exit $RC $(date -u +%FT%TZ)] GPU after: $(nvidia-smi --query-gpu=memory.used --format=csv,noheader)"
exit $RC
