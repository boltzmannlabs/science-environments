#!/bin/bash
set -eu
BASE=/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task3_subagent/task_003_pd1_framework_guided_cdr_design/run_004_diffab_igdesign_comparison
cd "$BASE/runs/EVAL"
python3 r1_assemble_run004.py
python3 r1_build_outputs.py
python3 r1_build_report.py
echo R1_DONE
