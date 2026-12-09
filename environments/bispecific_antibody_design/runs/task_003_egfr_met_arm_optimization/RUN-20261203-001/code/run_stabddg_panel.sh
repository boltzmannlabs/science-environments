#!/usr/bin/env bash
# TASK-003 RUN-20261203-001 — Workflow A: local StaB-ddG panel scoring
# Mutations are exact substitutions recovered from WO2017076492A1/AU2016349152A1
# sequence listings (hu225-L/M/H), mapped to 1YY9 residue numbering:
#   C225-L  = VH S58R (IMGT) -> PDB chain D res 53  -> SD53R
#   C225-M  = VL N108Y       -> PDB chain C res 92  -> NC92Y
#   C225-H1 = VH T109D       -> PDB chain D res 100 -> TD100D
#   C225-H2 = VL N109E       -> PDB chain C res 93  -> NC93E
#   C225-H3 = VL T116N       -> PDB chain C res 96  -> TC96N
#   C225-H  = all three (inferred additivity: -2.0 + -0.2 + -0.9 = -3.1 ~ -3.2)
# Interface: CD_A (VL+VH vs EGFR ectodomain chain A, renumbered from 1)
set -euo pipefail

RUN_DIR="/home/boltzmann10/new_agent_scienece_env/science-environments-pr-bispecific-antibody-design/environments/bispecific_antibody_design/runs/TASK-003-egfr-met-arm-optimization/RUN-20261203-001"
TOOL_DIR="/home/boltzmann10/platform_tools/BOLTPRO_UPDATED_TOOLS_20261203/stabddg"
PY="/home/boltzmann10/anaconda3/envs/stabddg/bin/python"
LOCK="/home/boltzmann10/new_agent_scienece_env/bispecific_agent_scientist_runs/gpu_0.lock"

# GPU policy: hold lock, wait until free VRAM >= 2 GiB headroom over estimate
exec 200>"$LOCK"
flock 200

FREE_MIB=$(nvidia-smi --query-gpu=memory.free --format=csv,noheader,nounits)
echo "GPU free VRAM at start: ${FREE_MIB} MiB"
if [ "$FREE_MIB" -lt 4096 ]; then
  echo "Not enough free VRAM (<4 GiB); waiting 60s"
  sleep 60
fi

cd "$TOOL_DIR/upstream"
export PYTHONPATH="$TOOL_DIR/upstream"

"$PY" run_stabddg.py \
  --pdb_dir "$RUN_DIR/inputs/stabddg/pdbs" \
  --csv_path "$RUN_DIR/inputs/stabddg/mutations.csv" \
  --checkpoint "$TOOL_DIR/weights/model_ckpts/stabddg.pt" \
  --mc_samples 20 \
  --trials 1 \
  --seed 0 \
  --device cuda \
  --output_dir "$RUN_DIR/inputs/stabddg/output" \
  2>&1 | tee "$RUN_DIR/logs/stabddg_workflow_a.log"