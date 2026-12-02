#!/bin/bash
# G1.E5: Boltz2 concordance for shortlist + comparators; per-record flock (COND-7)
set -u
BASE=/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task3_subagent/task_003_pd1_framework_guided_cdr_design/run_004_diffab_igdesign_comparison
OUT=$BASE/runs/EVAL
BZ=/home/boltzmann10/anaconda3/envs/struct-filter/bin/boltz
LOCK=/home/boltzmann10/MONOCLONAL_SUBAGENT/shared_gpu_stage.lock
LOG=$OUT/boltz2/bz_driver_run004.log
mkdir -p "$OUT/boltz2"
cd "$OUT" || exit 1
python3 "$OUT/bz_prep.py" > "$OUT/bz_prep.log" 2>&1
IDS=$(python3 -c "
import csv
sl=[r['candidate_id'] for r in csv.DictReader(open('$BASE/pd1_results/shortlist.csv'))]
print('\n'.join(sl+['comparator_H965','comparator_D12']))")
N=$(echo "$IDS" | wc -l)
echo "=== run004 boltz2 start $(date -u +%FT%TZ) records=$N ===" >> "$LOG"
for cid in $IDS; do
  d=$OUT/boltz2/$cid
  y=$d/${cid}.yaml
  if [ -f "$d/.done" ]; then echo "[$(date -u +%T)] SKIP $cid" >> "$LOG"; continue; fi
  if [ ! -f "$y" ]; then echo "[$(date -u +%T)] NOYAML $cid" >> "$LOG"; continue; fi
  echo "[$(date -u +%T)] RUN $cid" >> "$LOG"
  flock -n -E 75 "$LOCK" -c "'$BZ' predict '$y' --out_dir '$d' --cache /home/boltzmann10/.boltz --model boltz2 --checkpoint /home/boltzmann10/.boltz/boltz2_conf.ckpt --accelerator gpu --devices 1 --num_workers 0 --preprocessing-threads 1 --recycling_steps 3 --sampling_steps 200 --diffusion_samples 1 --max_parallel_samples 1 --seed 37 --output_format pdb --write_full_pae --write_full_pde --no_kernels" >> "$LOG" 2>&1
  rc=$?
  if [ $rc -eq 75 ]; then echo "[$(date -u +%T)] WAIT $cid" >> "$LOG"; sleep 60; flock -n -E 75 "$LOCK" -c "'$BZ' predict '$y' --out_dir '$d' --cache /home/boltzmann10/.boltz --model boltz2 --checkpoint /home/boltzmann10/.boltz/boltz2_conf.ckpt --accelerator gpu --devices 1 --num_workers 0 --preprocessing-threads 1 --recycling_steps 3 --sampling_steps 200 --diffusion_samples 1 --max_parallel_samples 1 --seed 37 --output_format pdb --write_full_pae --write_full_pde --no_kernels" >> "$LOG" 2>&1; rc=$?; fi
  if [ $rc -eq 75 ]; then echo "[$(date -u +%T)] DEFER $cid" >> "$LOG"; continue; fi
  if ls "$d"/boltz_results_${cid}/predictions/${cid}/confidence_${cid}_model_0.json >/dev/null 2>&1; then
    touch "$d/.done"; echo "[$(date -u +%T)] OK $cid" >> "$LOG"
  else
    echo "[$(date -u +%T)] NOCONF $cid rc=$rc" >> "$LOG"
  fi
done
python3 "$OUT/boltz2/bz_collect.py" >> "$LOG" 2>&1
n_done=$(find "$OUT/boltz2" -name ".done" 2>/dev/null | wc -l)
echo "boltz2_done=$n_done/$N"
[ "$n_done" -ge "$N" ] || exit 75
