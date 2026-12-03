#!/bin/bash
# Full-panel scoring driver: one GPU stage at a time, lock acquired per stage.
set -u
SRC=/home/boltzmann10/new_agent_scienece_env/antibody_design/task_019_abbibench_antibody_affinity_ranking/run_001_subagent_20261129T105945Z/research/AbBiBench_pinned
BASE=/home/boltzmann10/new_agent_scienece_env/antibody_design/task_019_abbibench_antibody_affinity_ranking/run_001_subagent_20261129T105945Z/src/task_019_abbibench_antibody_affinity_ranking/run_001_subagent_20261129T105945Z
LOCK=/home/boltzmann10/MONOCLONAL_SUBAGENT/shared_gpu_stage.lock
RESULTS=/home/boltzmann10/new_agent_scienece_env/antibody_design/task_019_abbibench_antibody_affinity_ranking/run_001_subagent_20261129T105945Z/results/task_019_abbibench_antibody_affinity_ranking/run_001_subagent_20261129T105945Z/raw
mkdir -p "$RESULTS"
echo "DRIVER_START $(date -u +%FT%TZ)" > "$BASE/execution/driver.log"

run_stage() {
  local name=$1 wd=$2; shift 2
  echo "STAGE_START $name $(date -u +%FT%TZ)" >> "$BASE/execution/driver.log"
  ( cd "$wd" && flock -x 9 && \
      "$@" > "$BASE/execution/${name}.full.log" 2>&1 ) 9>"$LOCK"
  local rc=$?
  echo "STAGE_END $name rc=$rc $(date -u +%FT%TZ)" >> "$BASE/execution/driver.log"
  return $rc
}

run_stage mpnn "$BASE/execution/work_mpnn" \
  /home/boltzmann10/anaconda3/envs/proteinmpnn/bin/python \
  "$SRC/models/ProteinMPNN/get_model_log_likelihood_sequential_onGPU.py" \
  --name 5a12_ang2 --gpu 0 --seed 42 --mpnn_path "$SRC/models/ProteinMPNN"
cp "$BASE/execution/work_mpnn/notebooks/scoring_outputs/5a12_ang2_benchmarking_data_ProteinMPNN_scores.csv" "$RESULTS/scores_ProteinMPNN.csv"

run_stage esmif "$BASE/execution/work_esmif" \
  /home/boltzmann10/anaconda3/envs/ppiflow/bin/python \
  "$BASE/code/legacy_ckpt_launcher.py" "$SRC/models/ESM-IF/get_model_log_likelihood.py" \
  --name 5a12_ang2 --json_file data/metadata.json --gpu 0 \
  --output_dir notebooks/scoring_outputs --checkpoint "$BASE/inputs/checkpoints/esm_if1_20220410.pt"
cp "$BASE/execution/work_esmif/notebooks/scoring_outputs/panel_paired_for_scoring_ESMIF1_scores.csv" "$RESULTS/scores_ESM-IF1.csv"

run_stage antifold "$BASE/execution/work_antifold" \
  /home/boltzmann10/anaconda3/envs/ppiflow/bin/python \
  "$BASE/code/legacy_ckpt_launcher.py" "$SRC/models/AntiFold/get_model_log_likelihood.py" \
  --name 5a12_ang2 --json_file data/metadata.json --gpu 0 \
  --output_dir notebooks/scoring_outputs --checkpoint "$BASE/inputs/checkpoints/antifold_model.pt"
cp "$BASE/execution/work_antifold/notebooks/scoring_outputs/panel_paired_for_scoring_Antifold_scores.csv" "$RESULTS/scores_AntiFold.csv"

echo "DRIVER_END $(date -u +%FT%TZ)" >> "$BASE/execution/driver.log"
