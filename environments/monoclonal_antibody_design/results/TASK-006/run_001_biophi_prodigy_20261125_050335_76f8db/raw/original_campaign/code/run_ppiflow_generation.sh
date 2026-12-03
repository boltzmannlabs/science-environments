#!/bin/bash
# wfA generation: PPIFlow nanobody-mode CDR codesign on the fixed 3EAK-A framework.
# Three runs: HA (5VLI chain B, hotspots 521/545/552), RSV-A (7LUC A305), RSV-B (7LUC B456).
# GPU stage: acquires /home/boltzmann10/MONOCLONAL_SUBAGENT/shared_gpu_stage.lock for each run.
# Launch recipe: absolute ppiflow env interpreter with inherited conda vars cleared (scoped
# fix for agent-runtime CONDA_SHLVL pollution; no global profile change).
set -euo pipefail
PPY=/home/boltzmann10/anaconda3/envs/ppiflow/bin/python
PPIFLOW=/home/boltzmann10/agent_sci_boltpro_errors_tools/PPIFlow
cd $PPIFLOW
export PYTHONPATH=$PPIFLOW
unset CONDA_DEFAULT_ENV CONDA_SHLVL CONDA_PROMPT_MODIFIER CONDA_PYTHON_EXE CONDA_PREFIX 2>/dev/null || true

RUN=/home/boltzmann10/new_agent_scienece_env/antibody_design/task_006_vhh_ha_rsv_fixed_framework_design/run_001_ppiflow_antibmpnn_boltz2
GEN=$RUN/wfA/generation_inputs
OUT_HA=$RUN/wfA/generation/HA
OUT_RSA=$RUN/wfA/generation/RSV_A
OUT_RSB=$RUN/wfA/generation/RSV_B
mkdir -p "$OUT_HA" "$OUT_RSA" "$OUT_RSB"

# CDR lengths: task requests output loops 7/6/5-13 -> CDRH1 fixed 7, CDRH2 fixed 6, CDRH3 sampled 5-13
CDRLEN='CDRH1,7-7,CDRH2,6-6,CDRH3,5-13'
WEIGHTS=/home/boltzmann10/feb_work/model/nanobody.ckpt
CONFIG=/home/boltzmann10/agent_sci_boltpro_errors_tools/PPIFlow/configs/inference_nanobody.yaml
N=10

run_one () {
  local name=$1 antigen=$2 chain=$3 hotspots=$4 outdir=$5
  echo "=== [$(date -u +%FT%TZ)] run $name: antigen chain $chain hotspots $hotspots ==="
  flock -w 3600 /home/boltzmann10/MONOCLONAL_SUBAGENT/shared_gpu_stage.lock \
    $PPY sample_antibody_nanobody.py \
      --antigen_pdb "$antigen" \
      --framework_pdb "$GEN/framework_3eakA_nocdr.pdb" \
      --antigen_chain "$chain" \
      --heavy_chain A \
      --specified_hotspots "$hotspots" \
      --cdr_length "$CDRLEN" \
      --samples_per_target $N \
      --config "$CONFIG" \
      --model_weights "$WEIGHTS" \
      --output_dir "$outdir" \
      --name "$name" 2>&1 | tee "$outdir/${name}_run.log"
}

run_one nanobody_ha  "$GEN/ag_ha_5vli_B.pdb"  B "B521,B545,B552" "$OUT_HA"
run_one nanobody_rsva "$GEN/ag_rsv_7luc_A_relabel_T.pdb" T "T305"           "$OUT_RSA"
run_one nanobody_rsvb "$GEN/ag_rsv_7luc_B_relabel_T.pdb" T "T456"           "$OUT_RSB"
echo "=== [$(date -u +%FT%TZ)] all PPIFlow runs done ==="
