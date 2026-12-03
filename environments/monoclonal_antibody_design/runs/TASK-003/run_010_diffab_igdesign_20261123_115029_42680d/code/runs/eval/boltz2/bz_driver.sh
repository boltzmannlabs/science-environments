#!/usr/bin/env bash
# EV.boltz2 driver: shortlist(10)+comparators(2), offline single-seq MSA, seed 37,
# matched argv pattern from task_002 (same knobs for every record incl. comparators).
set -u
BASE=/home/boltzmann10/MONOCLONAL_SUBAGENT/fresh_mab_campaign_20261120T071458Z/task_003_pd1_framework_guided_cdr_design
OUT=$BASE/runs/EVAL
BZ=/home/boltzmann10/anaconda3/envs/struct-filter/bin/boltz
LOG=$OUT/boltz2/bz_driver.log
mkdir -p "$OUT/boltz2"
cd "$OUT" || exit 1
echo "=== boltz2 driver start $(date -u +%FT%TZ) pid $$ ===" >> "$LOG"
for cid in $(ls "$OUT/boltz2" | grep -vE '\.log|\.json'); do :; done 2>/dev/null || true

IDS=$(python3 -c "
import csv, json
sl=[r['candidate_id'] for r in csv.DictReader(open('$BASE/runs/shortlist.csv'))]
print('\n'.join(sl+['comparator_H965','comparator_D12']))")

for cid in $IDS; do
  d=$OUT/boltz2/$cid
  y=$d/${cid}.yaml
  if [ -f "$d/.done" ]; then echo "[$(date -u +%T)] SKIP $cid" >> "$LOG"; continue; fi
  if [ ! -f "$y" ]; then echo "[$(date -u +%T)] NOYAML $cid" >> "$LOG"; continue; fi
  echo "[$(date -u +%T)] RUN $cid" >> "$LOG"
  if "$BZ" predict "$y" --out_dir "$d" --cache /home/boltzmann10/.boltz \
      --model boltz2 --checkpoint /home/boltzmann10/.boltz/boltz2_conf.ckpt \
      --accelerator gpu --devices 1 --num_workers 0 --preprocessing-threads 1 \
      --recycling_steps 3 --sampling_steps 200 --diffusion_samples 1 \
      --max_parallel_samples 1 --seed 37 --output_format pdb \
      --write_full_pae --write_full_pde --no_kernels >> "$LOG" 2>&1; then
    if ls "$d"/boltz_results_${cid}/predictions/${cid}/confidence_${cid}_model_0.json >/dev/null 2>&1; then
      touch "$d/.done"
      echo "[$(date -u +%T)] OK $cid" >> "$LOG"
    else
      echo "[$(date -u +%T)] NOCONF $cid" >> "$LOG"
    fi
  else
    echo "[$(date -u +%T)] FAIL $cid rc=$?" >> "$LOG"
  fi
done
echo "=== boltz2 driver end $(date -u +%FT%TZ) ===" >> "$LOG"
