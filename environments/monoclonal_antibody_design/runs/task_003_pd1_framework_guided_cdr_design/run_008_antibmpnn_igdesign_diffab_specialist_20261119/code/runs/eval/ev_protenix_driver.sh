#!/usr/bin/env bash
# EV.protenix driver v2: one record at a time, seeds 101,102,103 x5 samples.
# Correct completion check: prot_out/<taskname>/seed_*/predictions/*.cif (15) + conf (15).
# Skips records already complete; retries (once) any record with partial output.
set -u
BASE=/home/boltzmann10/MONOCLONAL_SUBAGENT/task_003_pd1_framework_guided_cdr_design
OUT=$BASE/runs/EVAL
PY=/home/boltzmann10/anaconda3/envs/protenix_fresh/bin/python
PROT=/home/boltzmann10/anaconda3/envs/protenix_fresh/bin/protenix
LOG=$OUT/ev_protenix_driver.log
POOL_FILE=$OUT/ev_eval_pool.json

cd "$OUT" || exit 1
echo "=== driver-v2 start $(date -u +%FT%TZ) pid $$ ===" >> "$LOG"

count_complete() {  # $1 = record dir
  local n_cif n_conf
  n_cif=$(find "$1/prot_out" -name "*.cif" 2>/dev/null | wc -l)
  n_conf=$(find "$1/prot_out" -name "*summary_confidence*.json" 2>/dev/null | wc -l)
  echo "$n_cif $n_conf"
}

IDS=$($PY -c "import json;print('\n'.join(json.load(open('$POOL_FILE'))['eval_pool']))")
for cid in $IDS; do
  d=$OUT/protenix/$cid
  read n_cif n_conf <<< "$(count_complete "$d")"
  if [ "$n_cif" -eq 15 ] && [ "$n_conf" -eq 15 ]; then
    touch "$d/prot_out/.done"
    echo "[$(date -u +%T)] SKIP $cid (already complete)" >> "$LOG"
    continue
  fi
  echo "[$(date -u +%T)] RUN $cid start" >> "$LOG"
  rm -rf "$d/prot_out"
  if "$PROT" pred -i "$d/tasks.json" -o "$d/prot_out" \
       -n protenix_base_default_v1.0.0 -s 101,102,103 >> "$LOG" 2>&1; then
    read n_cif n_conf <<< "$(count_complete "$d")"
    if [ "$n_cif" -eq 15 ] && [ "$n_conf" -eq 15 ]; then
      touch "$d/prot_out/.done"
      echo "[$(date -u +%T)] OK $cid (15 cifs, 15 conf)" >> "$LOG"
    else
      echo "[$(date -u +%T)] INCOMPLETE $cid (cif=$n_cif conf=$n_conf)" >> "$LOG"
      echo "$cid incomplete_output cif=$n_cif conf=$n_conf" > "$d/.fail_reason"
    fi
  else
    rc=$?
    echo "[$(date -u +%T)] FAIL $cid rc=$rc" >> "$LOG"
    echo "$cid protenix_rc=$rc" > "$d/.fail_reason"
  fi
done
echo "=== driver end $(date -u +%FT%TZ) ===" >> "$LOG"
