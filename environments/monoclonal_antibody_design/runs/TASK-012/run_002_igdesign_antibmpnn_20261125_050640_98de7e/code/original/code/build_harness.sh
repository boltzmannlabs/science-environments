#!/usr/bin/env bash
# SN3_harness_v2 wrapper: build harness modules + selftest -> declared v2 outputs.
set -euo pipefail
ROOT=/home/boltzmann10/new_agent_scienece_env/antibody_design/task_012_acvr2b_igdesign_cdr_redesign
cd "$ROOT"
exec /home/boltzmann10/anaconda3/bin/python code/build_harness_v2.py
