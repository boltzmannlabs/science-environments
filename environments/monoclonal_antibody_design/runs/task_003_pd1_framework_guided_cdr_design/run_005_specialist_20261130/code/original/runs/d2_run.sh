#!/bin/bash
# G1.D2 IgDesign fp16 (COND-6: run004 driver copy, RUN constant only; seeds 2000..2031 kept)
set -x
RUN=/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task3_subagent/task_003_pd1_framework_guided_cdr_design/run_004_diffab_igdesign_comparison/runs/W2
PY=/home/boltzmann10/anaconda3/envs/igdesign/bin/python
mkdir -p "$RUN/inputs" "$RUN/outputs" "$RUN/logs"
cp -n /home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task3_subagent/task_003_pd1_framework_guided_cdr_design/run_004_diffab_igdesign_comparison/inputs/stage0_complex.pdb "$RUN/inputs/stage0_complex.pdb"
flock -n -E 75 /home/boltzmann10/MONOCLONAL_SUBAGENT/shared_gpu_stage.lock -c "$PY '$RUN/w2_design_driver_run004.py' > '$RUN/logs/d2_design_run.log' 2>&1"
exit $?
