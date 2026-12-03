#!/usr/bin/env bash
# WFB_gen_v2: IgDesign HCDR123 generation (1-shot then 100), GPU-exclusive.
set -euo pipefail
ROOT=/home/boltzmann10/new_agent_scienece_env/antibody_design/task_012_acvr2b_igdesign_cdr_redesign
IGENV=/home/boltzmann10/anaconda3/envs/igdesign/bin/python
REPO=/home/boltzmann10/agent_sci_boltpro_errors_tools/igdesign
cd "$ROOT"
export PYTHONPATH="$REPO/src:$REPO"
nvidia-smi --query-gpu=memory.used,memory.total,utilization.gpu --format=csv
$IGENV code/run_igdesign_task012.py --config code/hcdr123_1shot_v2.yaml
nvidia-smi --query-gpu=memory.used,memory.total --format=csv
$IGENV code/run_igdesign_task012.py --config code/hcdr123_100_v2.yaml
nvidia-smi --query-gpu=memory.used,memory.total --format=csv
wc -l acvr2b_results/raw/hcdr123_igdesign_1shot_v2.csv acvr2b_results/raw/hcdr123_igdesign_100_v2.csv
