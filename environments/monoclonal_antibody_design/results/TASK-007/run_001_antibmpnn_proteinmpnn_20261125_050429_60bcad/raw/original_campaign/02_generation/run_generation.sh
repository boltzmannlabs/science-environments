#!/usr/bin/env bash
# G1/G2/G3 generation on the frozen parent backbone.
# G1: CDR1 26-33 via AntiBMPNN (antibmpnn_020.pt)
# G2: CDR3 mask via vanilla ProteinMPNN (v_48_020)
# G3: CDR3 mask via AntiBMPNN
# Predeclared: 1000 seqs/graph, temp 0.1, seed 37, backbone noise 0.
# GPU lock held for each run (cooperative, sequential here to bound VRAM).
set -uo pipefail

TASK_DIR="/home/boltzmann10/new_agent_scienece_env/antibody_design/task_007_huj3_gp120_fixed_framework_design"
RUN_DIR="$TASK_DIR/run_001_huj3_cdr_fixed_framework_design"
PREP="$RUN_DIR/01_preparation"
GEN="$RUN_DIR/02_generation"
LOG="$RUN_DIR/logs/generation.log"
LOCK="/home/boltzmann10/MONOCLONAL_SUBAGENT/shared_gpu_stage.lock"

ABMPNN_DIR=/home/boltzmann10/agent_sci_boltpro_errors_tools/antibmpnn
ABMPNN_PY=/home/boltzmann10/anaconda3/envs/abmpnn_gpu/bin/python
PMPNN_DIR=/home/boltzmann10/feb_work/ProteinMPNN
PMPNN_PY=/home/boltzmann10/anaconda3/envs/proteinmpnn/bin/python
VANILLA_W=/home/boltzmann10/agent_sci_boltpro_errors_tools/thermompnn/vanilla_model_weights

log() { echo "[$(date -u +%Y-%m-%dT%H:%M:%SZ)] $*" >> "$LOG"; }

log "=== generation start ==="
nvidia-smi --query-gpu=memory.used,memory.total --format=csv,noheader >> "$LOG"

exec 9>"$LOCK"
flock -x 9 || { log "GPU lock failed"; exit 1; }
log "GPU lock acquired"
nvidia-smi --query-gpu=memory.used --format=csv,noheader >> "$LOG"

# --- G1: AntiBMPNN CDR1 ---
mkdir -p "$GEN/g1_cdr1_antibmpnn/out"
cd "$ABMPNN_DIR"
env -u PYTHONPATH -u PYTHONHOME "$ABMPNN_PY" Running_AntiBMPNN_run.py \
  --pdb_path "$PREP/frozen_parent_model.pdb" \
  --chain_id_jsonl "$PREP/g1_cdr1_chain_id.jsonl" \
  --fixed_positions_jsonl "$PREP/g1_cdr1_fixed_positions.jsonl" \
  --path_to_model_weights "$ABMPNN_DIR/antibmpnn_model_weights" \
  --model_name "antibmpnn_020.pt" \
  --out_folder "$GEN/g1_cdr1_antibmpnn" \
  --num_seq_per_target 1000 --batch_size 10 --sampling_temp 0.1 --seed 37 >> "$LOG" 2>&1
log "G1 antibmpnn exit $?"

# --- G3: AntiBMPNN CDR3 ---
mkdir -p "$GEN/g3_cdr3_antibmpnn/out"
env -u PYTHONPATH -u PYTHONHOME "$ABMPNN_PY" Running_AntiBMPNN_run.py \
  --pdb_path "$PREP/frozen_parent_model.pdb" \
  --chain_id_jsonl "$PREP/g23_cdr3_chain_id.jsonl" \
  --fixed_positions_jsonl "$PREP/g23_cdr3_fixed_positions.jsonl" \
  --path_to_model_weights "$ABMPNN_DIR/antibmpnn_model_weights" \
  --model_name "antibmpnn_020.pt" \
  --out_folder "$GEN/g3_cdr3_antibmpnn" \
  --num_seq_per_target 1000 --batch_size 10 --sampling_temp 0.1 --seed 37 >> "$LOG" 2>&1
log "G3 antibmpnn exit $?"

# --- G2: ProteinMPNN vanilla CDR3 ---
mkdir -p "$GEN/g2_cdr3_pmpnn"
cd "$PMPNN_DIR"
env -u PYTHONPATH -u PYTHONHOME "$PMPNN_PY" protein_mpnn_run.py \
  --pdb_path "$PREP/frozen_parent_model.pdb" \
  --chain_id_jsonl "$PREP/g23_cdr3_chain_id.jsonl" \
  --fixed_positions_jsonl "$PREP/g23_cdr3_fixed_positions.jsonl" \
  --path_to_model_weights "$VANILLA_W" \
  --model_name "v_48_020.pt" \
  --out_folder "$GEN/g2_cdr3_pmpnn" \
  --num_seq_per_target 1000 --batch_size 10 --sampling_temp 0.1 --seed 37 >> "$LOG" 2>&1
log "G2 proteinmpnn exit $?"

nvidia-smi --query-gpu=memory.used --format=csv,noheader >> "$LOG"
log "=== generation done ==="
