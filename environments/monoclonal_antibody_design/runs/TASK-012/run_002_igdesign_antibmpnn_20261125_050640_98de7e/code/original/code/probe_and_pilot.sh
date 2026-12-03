#!/usr/bin/env bash
# SN1_igdesign_qualification_v2 wrapper (frozen command: bash code/probe_and_pilot.py -> this file name).
# Actual driver: code/probe_and_pilot.py under the igdesign conda env.
set -euo pipefail
ROOT=/home/boltzmann10/new_agent_scienece_env/antibody_design/task_012_acvr2b_igdesign_cdr_redesign
REPO=/home/boltzmann10/agent_sci_boltpro_errors_tools/igdesign
export PYTHONPATH="$REPO/src:$REPO"
cd "$ROOT"
exec /home/boltzmann10/anaconda3/envs/igdesign/bin/python code/probe_and_pilot.py
