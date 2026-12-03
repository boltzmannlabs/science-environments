#!/bin/bash
# G1.C1: collect both arms -> gateseq manifest -> gates -> eval pool (CPU)
set -eu
BASE=/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task3_subagent/task_003_pd1_framework_guided_cdr_design/run_004_diffab_igdesign_comparison
DIFFAB_PY=/home/boltzmann10/anaconda3/envs/diffab/bin/python
PROT_PY=/home/boltzmann10/anaconda3/envs/protenix_fresh/bin/python
cd "$BASE/runs/W3" && $DIFFAB_PY w3_collect_run004.py > "$BASE/runs/W3/logs/w3_collect.log" 2>&1
cd "$BASE/runs/W2" && $DIFFAB_PY w2_collect_run004.py > "$BASE/runs/W2/logs/w2_collect.log" 2>&1
cd "$BASE/runs/EVAL" && $DIFFAB_PY ev_prep.py > ev_prep.log 2>&1
cd "$BASE/runs/EVAL" && $PROT_PY ev_gateseq.py > ev_gateseq.log 2>&1
echo C1_DONE
