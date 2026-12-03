#!/usr/bin/env bash
# WFA_gen_v3: IgDesign HCDR3-only generation (1-shot then 100).
# GPU exclusion is provided by the runtime scheduler (it acquires shared_gpu_stage.lock
# and passes it as --gpu-fd); this script must NOT flock the same lock again.
set -euo pipefail
ROOT=/home/boltzmann10/new_agent_scienece_env/antibody_design/task_012_acvr2b_igdesign_cdr_redesign
IGENV=/home/boltzmann10/anaconda3/envs/igdesign/bin/python
REPO=/home/boltzmann10/agent_sci_boltpro_errors_tools/igdesign
cd "$ROOT"
export PYTHONPATH="$REPO/src:$REPO"
nvidia-smi --query-gpu=memory.used,memory.total,utilization.gpu --format=csv
$IGENV code/run_igdesign_task012.py --config code/hcdr3_1shot_v3.yaml
nvidia-smi --query-gpu=memory.used,memory.total --format=csv
$IGENV code/run_igdesign_task012.py --config code/hcdr3_100_v3.yaml
nvidia-smi --query-gpu=memory.used,memory.total --format=csv
wc -l acvr2b_results/raw/hcdr3_igdesign_1shot_v3.csv acvr2b_results/raw/hcdr3_igdesign_100_v3.csv
