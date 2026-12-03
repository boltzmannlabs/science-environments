#!/usr/bin/env bash
# P1: Boltz-2 monomer prediction of the 121-aa huJ3 parent -> frozen canonical backbone.
# Runs under the shared exclusive GPU lock (cooperative; releases on exit).
set -uo pipefail

TASK_DIR="/home/boltzmann10/new_agent_scienece_env/antibody_design/task_007_huj3_gp120_fixed_framework_design"
RUN_DIR="$TASK_DIR/run_001_huj3_cdr_fixed_framework_design"
PREP="$RUN_DIR/01_preparation"
LOG="$RUN_DIR/logs/p1_boltz2_parent.log"
LOCK="/home/boltzmann10/MONOCLONAL_SUBAGENT/shared_gpu_stage.lock"

BOLTZ=/home/boltzmann10/anaconda3/envs/struct-filter/bin/boltz
CKPT=/home/boltzmann10/.boltz/boltz2_conf.ckpt

mkdir -p "$PREP/boltz2_parent"

log() { echo "[$(date -u +%Y-%m-%dT%H:%M:%SZ)] $*" >> "$LOG"; }

log "=== P1 start ==="
nvidia-smi --query-gpu=memory.used,memory.total --format=csv,noheader >> "$LOG"
free -m | head -2 >> "$LOG"

exec 9>"$LOCK"
if flock -n 9; then
  log "GPU lock acquired"
else
  log "GPU lock BUSY - waiting (blocking)"
  flock -x 9 || { log "lock failed"; exit 1; }
  log "GPU lock acquired after wait"
fi
nvidia-smi --query-gpu=memory.used --format=csv,noheader >> "$LOG"

cd "$PREP/boltz2_parent"
env -u PYTHONPATH -u PYTHONHOME "$BOLTZ" predict "$PREP/parent.fasta" \
  --out_dir "$PREP/boltz2_parent" --cache /home/boltzmann10/.boltz \
  --checkpoint "$CKPT" --recycling_steps 3 \
  --output_format pdb --override >> "$LOG" 2>&1
RC=$?
log "boltz exit $RC"
nvidia-smi --query-gpu=memory.used --format=csv,noheader >> "$LOG"

if [ $RC -ne 0 ]; then
  log "=== P1 FAILED ==="
  exit $RC
fi
log "=== P1 done ==="
