#!/bin/bash
set -eu
BASE=/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task3_subagent/task_003_pd1_framework_guided_cdr_design/run_004_diffab_igdesign_comparison
cd "$BASE/runs/EVAL"
/home/boltzmann10/anaconda3/envs/protenix_fresh/bin/python ev_iface.py > ev_iface.log 2>&1
/home/boltzmann10/anaconda3/envs/protenix_fresh/bin/python ev_scores.py > ev_scores.log 2>&1
echo E2_DONE
