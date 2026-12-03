#!/bin/bash
# P-C generation launcher (frozen stage_manifest_CONT.json pilot_P_C).
# Identical to W-C run except: --bias_by_res_jsonl pc_bias_by_res.jsonl, --seed 2026.
set -euo pipefail

BASE=/home/boltzmann10/MONOCLONAL_SUBAGENT/fresh_mab_campaign_20261120T071458Z/task_002_pdl1_epitope_targeted_scfv_design
STAGE=$BASE/generation/pc_stage
RUNNER=/home/boltzmann10/agent_sci_boltpro_errors_tools/antibmpnn/Running_AntiBMPNN_run.py
PY=/home/boltzmann10/anaconda3/envs/abmpnn_gpu/bin/python
LOCK=/home/boltzmann10/MONOCLONAL_SUBAGENT/fresh_mab_campaign_20261120T071458Z/.shared_gpu.lock

mkdir -p "$STAGE/run"
ln -sfn /home/boltzmann10/agent_sci_boltpro_errors_tools/antibmpnn/antibmpnn_model_weights "$STAGE/antibmpnn_model_weights"
cp -f "$BASE/generation/wc_parent_HL.pdb" "$STAGE/run/pc_parent_HL.pdb"
cp -f "$BASE/generation/wc_fixed_pos.jsonl" "$STAGE/run/pc_fixed_pos.jsonl"
cp -f "$BASE/generation/pc_bias_by_res.jsonl" "$STAGE/run/pc_bias_by_res.jsonl"

# NOTE: fixed/bias jsonl records are keyed "wc_parent_HL" in W-C files; the staged
# pdb is renamed pc_parent_HL, so re-key the copies to the new record name.
/home/boltzmann10/anaconda3/bin/python /home/boltzmann10/MONOCLONAL_SUBAGENT/fresh_mab_campaign_20261120T071458Z/task_002_pdl1_epitope_targeted_scfv_design/generation/pc_rekey_jsonl.py

cd "$STAGE/run"
# Background-branch variant: blocking flock (waits for sibling task_003 protenix to
# release the shared lock) instead of -n -E 75 skip. Same serialization discipline,
# queued execution per user-authorized background branches. Documented in run log.
exec flock "$LOCK" "$PY" "$RUNNER" \
  --pdb_path pc_parent_HL.pdb \
  --pdb_path_chains "B C" \
  --fixed_positions_jsonl pc_fixed_pos.jsonl \
  --bias_by_res_jsonl pc_bias_by_res.jsonl \
  --out_folder "$BASE/generation/pc_antibmpnn_out" \
  --num_seq_per_target 64 \
  --batch_size 8 \
  --sampling_temp 0.25 \
  --save_score 1 \
  --model_name antibmpnn_020 \
  --seed 2026
