#!/bin/bash
# S01R3: local DiffAb codesign_multicdrs on the placed parent complex.
# The ledger scheduler already holds the shared GPU stage lock for this stage;
# this script must NOT re-acquire it (earlier double-acquire deadlocked).
set -uo pipefail
TASK_ROOT="/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task2_subagent"
REPO="/home/boltzmann10/Dileep_kumar/Rabies/design_setup/tool_repos/diffab"
PY="/home/boltzmann10/anaconda3/envs/diffab/bin/python"
OUT="$TASK_ROOT/execution/S01R3/out"
LOG="$TASK_ROOT/execution/S01R3/diffab_run.log"
mkdir -p "$OUT"

# clean inherited Python pollution (execution-procedure qualification rule)
unset PYTHONPATH PYTHONHOME

echo "[start $(date -u +%FT%TZ)] GPU before: $(nvidia-smi --query-gpu=memory.used --format=csv,noheader)"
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
