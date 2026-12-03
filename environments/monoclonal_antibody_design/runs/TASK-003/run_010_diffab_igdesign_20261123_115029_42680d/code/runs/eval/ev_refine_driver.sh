#!/usr/bin/env bash
# EV.protenix REFINEMENT driver (fresh campaign): shortlist + comparators only.
# Seeds 101,102,103 x 5 samples = 15 poses/record (frozen refinement tier).
# Replaces the screening 5-pose output for these 12 records (screening scores for
# non-shortlisted records remain from their own 5-pose runs; shortlist ranking uses
# best-of-15 refinement poses, matched 15-pose conditions for comparators too).
# Fair per-record lock admission (same policy as ev_screen_fair_driver.sh).
# Completion: 15 cif + 15 conf per record.
set -u
BASE=/home/boltzmann10/MONOCLONAL_SUBAGENT/fresh_mab_campaign_20261120T071458Z/task_003_pd1_framework_guided_cdr_design
OUT=$BASE/runs/EVAL
PY=/home/boltzmann10/anaconda3/envs/protenix_fresh/bin/python
PROT=/home/boltzmann10/anaconda3/envs/protenix_fresh/bin/protenix
LOCK=/home/boltzmann10/MONOCLONAL_SUBAGENT/fresh_mab_campaign_20261120T071458Z/.shared_gpu.lock
LOG=$OUT/ev_refine_driver.log

cd "$OUT" || exit 1
echo "=== refinement driver start $(date -u +%FT%TZ) pid $$ ===" >> "$LOG"

count_complete() {
  local n_cif n_conf
  n_cif=$(find "$1" -name "*.cif" 2>/dev/null | wc -l)
  n_conf=$(find "$1" -name "*summary_confidence*.json" 2>/dev/null | wc -l)
  echo "$n_cif $n_conf"
}

IDS=$(python3 -c "
import csv
sl=[r['candidate_id'] for r in csv.DictReader(open('$BASE/runs/shortlist.csv'))]
print('\n'.join(sl+['comparator_H965','comparator_D12']))")

for cid in $IDS; do
  d=$OUT/protenix/$cid
  if [ -f "$d/.refined" ]; then
    echo "[$(date -u +%T)] SKIP $cid (refined)" >> "$LOG"
    continue
  fi
  # archive the 5-pose screening output (preserved, not deleted)
  if [ -d "$d/prot_out" ]; then
    ts=$(date -u +%Y%m%dT%H%M%SZ)
    mv "$d/prot_out" "$d/prot_out.screen5.$ts"
    echo "[$(date -u +%T)] ARCHIVED screen5 $cid" >> "$LOG"
  fi
  flock -n -E 75 "$LOCK" -c "$PROT pred -i '$d/tasks.json' -o '$d/prot_out' -n protenix_base_default_v1.0.0 -s 101,102,103" >> "$LOG" 2>&1
  rc=$?
  if [ $rc -eq 75 ]; then
    echo "[$(date -u +%T)] WAIT $cid (lock busy; 60s)" >> "$LOG"
    sleep 60
    flock -n -E 75 "$LOCK" -c "$PROT pred -i '$d/tasks.json' -o '$d/prot_out' -n protenix_base_default_v1.0.0 -s 101,102,103" >> "$LOG" 2>&1
    rc=$?
  fi
  if [ $rc -eq 75 ]; then
    echo "[$(date -u +%T)] DEFER $cid" >> "$LOG"
    continue
  fi
  read n_cif n_conf <<< "$(count_complete "$d/prot_out")"
  if [ "$n_cif" -eq 15 ] && [ "$n_conf" -eq 15 ]; then
    touch "$d/.refined"
    echo "[$(date -u +%T)] OK $cid (15/15)" >> "$LOG"
  else
    echo "[$(date -u +%T)] INCOMPLETE $cid (cif=$n_cif conf=$n_conf rc=$rc)" >> "$LOG"
  fi
done
n_ref=$(find "$OUT/protenix" -name ".refined" 2>/dev/null | wc -l)
echo "=== refinement driver end $(date -u +%FT%TZ) refined=$n_ref/12 ===" >> "$LOG"
echo "refined_records=$n_ref/12"
