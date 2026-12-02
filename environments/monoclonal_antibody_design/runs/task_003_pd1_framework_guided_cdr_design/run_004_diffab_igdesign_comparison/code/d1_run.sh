#!/bin/bash
# G1.D1 DiffAb codesign [H_CDR3,L_CDR3] - frozen argv from w3_design.sh 8fcf3731; seed 20261123 (COND-5)
set -x
REPO=/home/boltzmann10/Dileep_kumar/Rabies/design_setup/tool_repos/diffab
RUN=/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task3_subagent/task_003_pd1_framework_guided_cdr_design/run_004_diffab_igdesign_comparison/runs
PY=/home/boltzmann10/anaconda3/envs/diffab/bin/python
mkdir -p "$RUN/logs"
rm -f "$RUN/logs/.gpu_monitor_on"; touch "$RUN/logs/.gpu_monitor_on"
( while [ -f "$RUN/logs/.gpu_monitor_on" ]; do
    nvidia-smi --query-gpu=memory.used,utilization.gpu --format=csv,noheader >> "$RUN/logs/d1_gpu_peak.log"
    sleep 2
  done ) &
cd "$REPO"
flock -n -E 75 /home/boltzmann10/MONOCLONAL_SUBAGENT/shared_gpu_stage.lock -c "$PY design_pdb.py '$RUN/W3/inputs/stage0_complex.pdb' --heavy H --light L -c '$RUN/W3/inputs/w3_h3l3_codesign.yml' -o '$RUN/out_h3l3_n32' -s 20261123 -b 8 -t h3l3 > '$RUN/logs/d1_design_run.log' 2>&1"
DESIGN_EXIT=$?
rm -f "$RUN/logs/.gpu_monitor_on"
echo "design_exit=$DESIGN_EXIT"
exit $DESIGN_EXIT
