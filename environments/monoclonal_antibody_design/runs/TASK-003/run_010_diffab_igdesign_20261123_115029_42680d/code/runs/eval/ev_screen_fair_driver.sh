#!/usr/bin/env bash
# EV.protenix FAIR screening driver v2 (fresh campaign): per-record lock admission.
# Scientifically identical to ev_screen_driver.sh (same tasks.json inputs, seed 101,
# 5 samples, protenix_base_default_v1.0.0, same 5cif+5conf completion gate).
# Fairness: the campaign GPU lock is acquired and released AROUND EACH RECORD, so
# sibling tasks can interleave between records. Partial outputs are ARCHIVED
# (prot_out.partial.<ts>) not deleted. Exit 75 from flock = resource wait, sleep+retry.
set -u
BASE=/home/boltzmann10/MONOCLONAL_SUBAGENT/fresh_mab_campaign_20261120T071458Z/task_003_pd1_framework_guided_cdr_design
OUT=$BASE/runs/EVAL
PY=/home/boltzmann10/anaconda3/envs/protenix_fresh/bin/python
PROT=/home/boltzmann10/anaconda3/envs/protenix_fresh/bin/protenix
LOCK=/home/boltzmann10/MONOCLONAL_SUBAGENT/fresh_mab_campaign_20261120T071458Z/.shared_gpu.lock
LOG=$OUT/ev_screen_fair_driver.log

cd "$OUT" || exit 1
echo "=== fair screening driver start $(date -u +%FT%TZ) pid $$ ===" >> "$LOG"

count_complete() {
  local n_cif n_conf
  n_cif=$(find "$1" -name "*.cif" 2>/dev/null | wc -l)
  n_conf=$(find "$1" -name "*summary_confidence*.json" 2>/dev/null | wc -l)
  echo "$n_cif $n_conf"
}

IDS=$($PY -c "import json;print('\n'.join(json.load(open('$OUT/ev_eval_pool.json'))['eval_pool']))")
for cid in $IDS; do
  d=$OUT/protenix/$cid
  # already complete? (from any earlier driver)
  read n_cif n_conf <<< "$(count_complete "$d/prot_out" 2>/dev/null || echo 0 0)"
  if [ -f "$d/prot_out/.done" ] && [ "$n_cif" -eq 5 ] && [ "$n_conf" -eq 5 ]; then
    echo "[$(date -u +%T)] SKIP $cid (complete)" >> "$LOG"
    continue
  fi
  # archive any partial output from an interrupted attempt (never delete)
  if [ -d "$d/prot_out" ]; then
    ts=$(date -u +%Y%m%dT%H%M%SZ)
    mv "$d/prot_out" "$d/prot_out.partial.$ts"
    echo "[$(date -u +%T)] ARCHIVED partial $cid -> prot_out.partial.$ts" >> "$LOG"
  fi
  # per-record lock admission: acquire lock, run ONE record, release
  flock -n -E 75 "$LOCK" -c "$PROT pred -i '$d/tasks.json' -o '$d/prot_out' -n protenix_base_default_v1.0.0 -s 101" >> "$LOG" 2>&1
  rc=$?
  if [ $rc -eq 75 ]; then
    echo "[$(date -u +%T)] WAIT $cid (lock busy; retrying in 60s)" >> "$LOG"
    sleep 60
    # retry this record once more in this pass
    flock -n -E 75 "$LOCK" -c "$PROT pred -i '$d/tasks.json' -o '$d/prot_out' -n protenix_base_default_v1.0.0 -s 101" >> "$LOG" 2>&1
    rc=$?
  fi
  if [ $rc -eq 75 ]; then
    echo "[$(date -u +%T)] DEFER $cid (lock still busy; will retry next pass)" >> "$LOG"
    continue
  fi
  read n_cif n_conf <<< "$(count_complete "$d/prot_out")"
  if [ "$n_cif" -eq 5 ] && [ "$n_conf" -eq 5 ]; then
    touch "$d/prot_out/.done"
    echo "[$(date -u +%T)] OK $cid (5 cifs, 5 conf)" >> "$LOG"
  else
    echo "[$(date -u +%T)] INCOMPLETE $cid (cif=$n_cif conf=$n_conf rc=$rc)" >> "$LOG"
  fi
done
n_done=$(find "$OUT/protenix" -name ".done" 2>/dev/null | wc -l)
if [ "$n_done" -ge 48 ]; then
  echo "=== fair screening driver COMPLETE $(date -u +%FT%TZ) done=$n_done/48 ===" >> "$LOG"
  echo "done_records=$n_done/48"
else
  echo "=== fair screening driver PASS-END $(date -u +%FT%TZ) done=$n_done/48 (rerun for deferred) ===" >> "$LOG"
  echo "done_records=$n_done/48 (pass incomplete; rerun driver)"
fi
