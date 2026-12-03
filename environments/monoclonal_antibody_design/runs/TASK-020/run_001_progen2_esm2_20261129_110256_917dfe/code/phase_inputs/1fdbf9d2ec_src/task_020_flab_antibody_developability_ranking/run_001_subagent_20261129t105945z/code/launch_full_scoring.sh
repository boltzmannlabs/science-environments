#!/usr/bin/env bash
# MAIN-owned full-panel launch: RAM -> GPU lock order, 2GiB headroom, one GPU scorer at a time.
set -euo pipefail
RUN=/home/boltzmann10/new_agent_scienece_env/antibody_design/task_020_flab_antibody_developability_ranking/run_001_subagent_20261129T105945Z
CODE="$RUN/src/task_020_flab_antibody_developability_ranking/run_001_subagent_20261129T105945Z/code/score_panel.py"
PY=/home/boltzmann10/anaconda3/envs/igdesign/bin/python
RAM=/home/boltzmann10/MONOCLONAL_SUBAGENT/shared_ram_stage.lock
GPU=/home/boltzmann10/MONOCLONAL_SUBAGENT/shared_gpu_stage.lock
LOG="$RUN/results/task_020_flab_antibody_developability_ranking/run_001_subagent_20261129T105945Z/raw/full_panel_launch.log"
exec 9>"$RAM"
flock 9
exec 8>"$GPU"
flock 8
# recheck live admission while holding both locks
free_mb=$(free -m | awk '/^Mem:/ {print $7}')
vram_free=$(nvidia-smi --query-gpu=memory.free --format=csv,noheader,nounits | head -1)
util=$(nvidia-smi --query-gpu=utilization.gpu --format=csv,noheader,nounits | head -1)
echo "$(date -u +%FT%TZ) admission free_ram_mb=$free_mb free_vram_mb=$vram_free gpu_util=$util" | tee -a "$LOG"
if [ "$free_mb" -lt 2048 ] || [ "$vram_free" -lt 2048 ] || [ "$util" -ge 90 ]; then
  echo "DEFER: capacity below 2GiB reserve or busy GPU" | tee -a "$LOG"; exit 75
fi
export OMP_NUM_THREADS=2 MKL_NUM_THREADS=2
for method in G1_progen2_small G2_esm2_150m; do
  for i in $(seq 0 8); do
    start=$((i*500)); end=$((start+500))
    if [ "$end" -gt 4275 ]; then end=4275; fi
    out="$RUN/results/task_020_flab_antibody_developability_ranking/run_001_subagent_20261129T105945Z/raw/scores_${method}_$(printf '%04d' $start)_$(printf '%04d' $end).csv"
    if [ -f "$out" ]; then
      echo "$(date -u +%FT%TZ) SKIP existing $method $start $end" | tee -a "$LOG"; continue
    fi
    echo "$(date -u +%FT%TZ) start $method $start $end" | tee -a "$LOG"
    env -u PYTHONPATH -u PYTHONHOME "$PY" "$CODE" --method "$method" --start "$start" --end "$end" --device cuda 2>>"$LOG" | tee -a "$LOG"
  done
done
echo "$(date -u +%FT%TZ) COMPLETE" | tee -a "$LOG"
