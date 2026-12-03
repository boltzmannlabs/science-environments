#!/bin/bash
set -euo pipefail
PPY=/home/boltzmann10/anaconda3/envs/ppiflow/bin/python
PPIFLOW=/home/boltzmann10/agent_sci_boltpro_errors_tools/PPIFlow
cd $PPIFLOW
export PYTHONPATH=$PPIFLOW
unset CONDA_DEFAULT_ENV CONDA_SHLVL CONDA_PROMPT_MODIFIER CONDA_PYTHON_EXE CONDA_PREFIX 2>/dev/null || true
RUN=/home/boltzmann10/new_agent_scienece_env/antibody_design/task_006_vhh_ha_rsv_fixed_framework_design/run_001_ppiflow_antibmpnn_boltz2
GEN=$RUN/wfA/generation_inputs
mkdir -p $RUN/wfA/generation/RSV_A $RUN/wfA/generation/RSV_B
run_one () {
  local name=$1 antigen=$2 chain=$3 hotspots=$4 outdir=$5
  echo "=== [$(date -u +%FT%TZ)] run $name: chain $chain hotspots $hotspots ==="
  flock -w 3600 /home/boltzmann10/MONOCLONAL_SUBAGENT/shared_gpu_stage.lock \
    $PPY sample_antibody_nanobody.py \
      --antigen_pdb "$antigen" --framework_pdb "$GEN/framework_3eakA_nocdr.pdb" \
      --antigen_chain "$chain" --heavy_chain A --specified_hotspots "$hotspots" \
      --cdr_length 'CDRH1,7-7,CDRH2,6-6,CDRH3,5-13' --samples_per_target 10 \
      --config $PPIFLOW/configs/inference_nanobody.yaml \
      --model_weights /home/boltzmann10/feb_work/model/nanobody.ckpt \
      --output_dir "$outdir" --name "$name" 2>&1 | tee "$outdir/${name}_run.log"
}
run_one nanobody_rsva "$GEN/ag_rsv_7luc_A_relabel_T.pdb" T "T305" "$RUN/wfA/generation/RSV_A"
run_one nanobody_rsvb "$GEN/ag_rsv_7luc_B_relabel_T.pdb" T "T456" "$RUN/wfA/generation/RSV_B"
echo "=== [$(date -u +%FT%TZ)] RSV runs done ==="
