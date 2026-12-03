#!/bin/bash
# G1.E1: Protenix sequence-only screening, seed 101 x5, fair per-record lock admission
set -u
BASE=/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task3_subagent/task_003_pd1_framework_guided_cdr_design/run_004_diffab_igdesign_comparison
OUT=$BASE/runs/EVAL
PY=/home/boltzmann10/anaconda3/envs/protenix_fresh/bin/python
PROT=/home/boltzmann10/anaconda3/envs/protenix_fresh/bin/protenix
LOCK=/home/boltzmann10/MONOCLONAL_SUBAGENT/shared_gpu_stage.lock
LOG=$OUT/ev_screen_run004.log
N_EXPECT=$(python3 -c "import json;print(len(json.load(open('$OUT/ev_eval_pool.json'))['eval_pool']))")
cd "$OUT" || exit 1
$PY ev_protenix_prep.py > ev_protenix_prep.log 2>&1 || exit 1
echo "=== run004 fair screening driver start $(date -u +%FT%TZ) pid $$ pool=$N_EXPECT ===" >> "$LOG"
count_complete() { local a b; a=$(find "$1" -name "*.cif" 2>/dev/null | wc -l); b=$(find "$1" -name "*summary_confidence*.json" 2>/dev/null | wc -l); echo "$a $b"; }
IDS=$(python3 -c "import json;print('\n'.join(json.load(open('$OUT/ev_eval_pool.json'))['eval_pool']))")
for cid in $IDS; do
  d=$OUT/protenix/$cid
  read n_cif n_conf <<< "$(count_complete "$d/prot_out")"
  if [ -f "$d/prot_out/.done" ] && [ "$n_cif" -eq 5 ] && [ "$n_conf" -eq 5 ]; then echo "[$(date -u +%T)] SKIP $cid" >> "$LOG"; continue; fi
  if [ -d "$d/prot_out" ]; then ts=$(date -u +%Y%m%dT%H%M%SZ); mv "$d/prot_out" "$d/prot_out.partial.$ts"; echo "[$(date -u +%T)] ARCHIVED partial $cid" >> "$LOG"; fi
  flock -n -E 75 "$LOCK" -c "$PROT pred -i '$d/tasks.json' -o '$d/prot_out' -n protenix_base_default_v1.0.0 -s 101" >> "$LOG" 2>&1
  rc=$?
  if [ $rc -eq 75 ]; then echo "[$(date -u +%T)] WAIT $cid" >> "$LOG"; sleep 60; flock -n -E 75 "$LOCK" -c "$PROT pred -i '$d/tasks.json' -o '$d/prot_out' -n protenix_base_default_v1.0.0 -s 101" >> "$LOG" 2>&1; rc=$?; fi
  if [ $rc -eq 75 ]; then echo "[$(date -u +%T)] DEFER $cid" >> "$LOG"; continue; fi
  read n_cif n_conf <<< "$(count_complete "$d/prot_out")"
  if [ "$n_cif" -eq 5 ] && [ "$n_conf" -eq 5 ]; then touch "$d/prot_out/.done"; echo "[$(date -u +%T)] OK $cid" >> "$LOG"; else echo "[$(date -u +%T)] INCOMPLETE $cid cif=$n_cif conf=$n_conf rc=$rc" >> "$LOG"; fi
done
n_done=$(find "$OUT/protenix" -name ".done" 2>/dev/null | wc -l)
echo "done_records=$n_done/$N_EXPECT"
[ "$n_done" -ge "$N_EXPECT" ] || exit 75
