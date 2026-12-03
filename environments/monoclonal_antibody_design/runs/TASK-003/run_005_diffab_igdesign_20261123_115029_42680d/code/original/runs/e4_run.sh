#!/bin/bash
# G1.E4: Protenix refinement tier seeds 101,102,103 x5 for shortlist + comparators
set -u
BASE=/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task3_subagent/task_003_pd1_framework_guided_cdr_design/run_004_diffab_igdesign_comparison
OUT=$BASE/runs/EVAL
PROT=/home/boltzmann10/anaconda3/envs/protenix_fresh/bin/protenix
LOCK=/home/boltzmann10/MONOCLONAL_SUBAGENT/shared_gpu_stage.lock
LOG=$OUT/ev_refine_run004.log
cd "$OUT" || exit 1
count_complete() { local a b; a=$(find "$1" -name "*.cif" 2>/dev/null | wc -l); b=$(find "$1" -name "*summary_confidence*.json" 2>/dev/null | wc -l); echo "$a $b"; }
IDS=$(python3 -c "
import csv
sl=[r['candidate_id'] for r in csv.DictReader(open('$BASE/pd1_results/shortlist.csv'))]
print('\n'.join(sl+['comparator_H965','comparator_D12']))")
N=$(echo "$IDS" | wc -l)
echo "=== run004 refinement start $(date -u +%FT%TZ) records=$N ===" >> "$LOG"
for cid in $IDS; do
  d=$OUT/protenix/$cid
  if [ -f "$d/.refined" ]; then echo "[$(date -u +%T)] SKIP $cid" >> "$LOG"; continue; fi
  if [ -d "$d/prot_out" ]; then ts=$(date -u +%Y%m%dT%H%M%SZ); mv "$d/prot_out" "$d/prot_out.screen5.$ts"; echo "[$(date -u +%T)] ARCHIVED screen5 $cid" >> "$LOG"; fi
  flock -n -E 75 "$LOCK" -c "$PROT pred -i '$d/tasks.json' -o '$d/prot_out' -n protenix_base_default_v1.0.0 -s 101,102,103" >> "$LOG" 2>&1
  rc=$?
  if [ $rc -eq 75 ]; then echo "[$(date -u +%T)] WAIT $cid" >> "$LOG"; sleep 60; flock -n -E 75 "$LOCK" -c "$PROT pred -i '$d/tasks.json' -o '$d/prot_out' -n protenix_base_default_v1.0.0 -s 101,102,103" >> "$LOG" 2>&1; rc=$?; fi
  if [ $rc -eq 75 ]; then echo "[$(date -u +%T)] DEFER $cid" >> "$LOG"; continue; fi
  read n_cif n_conf <<< "$(count_complete "$d/prot_out")"
  if [ "$n_cif" -eq 15 ] && [ "$n_conf" -eq 15 ]; then touch "$d/.refined"; echo "[$(date -u +%T)] OK $cid 15/15" >> "$LOG"; else echo "[$(date -u +%T)] INCOMPLETE $cid cif=$n_cif conf=$n_conf" >> "$LOG"; fi
done
n_ref=$(find "$OUT/protenix" -name ".refined" 2>/dev/null | wc -l)
echo "refined_records=$n_ref/$N"
[ "$n_ref" -ge "$N" ] || exit 75
