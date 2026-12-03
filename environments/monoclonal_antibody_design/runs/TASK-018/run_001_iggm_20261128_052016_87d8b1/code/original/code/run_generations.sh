#!/bin/bash
# Task 018 run_001 generation driver. Stage commands are frozen in plan.json.
# Uses the shared GPU lock and warm task-root checkpoints; one process at a time.
set -u
RUN=/home/boltzmann10/new_agent_scienece_env/antibody_design/task_018_iggm_paired_cdr_sequence_structure_codesign/run_001_subagent_20261128T051639Z
IG=/home/boltzmann10/MONOCLONAL_SUBAGENT/task_018_iggm_paired_cdr_sequence_structure_codesign/run_002_20261122T130920Z/tools/IgGM
PY=/home/boltzmann10/anaconda3/envs/iggm_06abc563/bin/python
LOCK=/home/boltzmann10/MONOCLONAL_SUBAGENT/shared_gpu_stage.lock
EP="54 55 56 61 62 63 64 66 78 84 123 124 125 127"
cd "$RUN" || exit 1
for WF in A B; do
  for SEED in 20261128 20261129 20261130 20261131 20261132; do
    OUT="$RUN/raw/wf${WF}_seed_${SEED}"
    mkdir -p "$OUT"
    if ls "$OUT"/*_0.pdb >/dev/null 2>&1; then echo "SKIP $WF $SEED complete"; continue; fi
    EXTRA=""
    [ "$WF" = "B" ] && EXTRA="--init_structure_dir $RUN/inputs/wfB_init_frame_only"
    echo "START $(date -u +%FT%TZ) WF=$WF seed=$SEED"
    flock -w 21600 "$LOCK" env -i HOME=/home/boltzmann10 PATH=/home/boltzmann10/anaconda3/envs/iggm_06abc563/bin:/usr/bin:/bin \
      "$PY" "$IG/design.py" --fasta "$RUN/inputs/8tbq_sns101_allcdr_design.fasta" \
      --antigen "$RUN/inputs/8tbq_vista_antigen_only.pdb" --output "$OUT" \
      --num_samples 1 --steps 10 --temperature 1 --chunk_size 32 --device cuda:0 \
      --seed "$SEED" --epitope $EP $EXTRA > "$OUT/execution.log" 2>&1
    RC=$?
    NPDB=$(ls "$OUT"/*_0.pdb 2>/dev/null | wc -l)
    echo "END $(date -u +%FT%TZ) WF=$WF seed=$SEED rc=$RC n_pdb=$NPDB"
  done
done
echo "ALL_DONE $(date -u +%FT%TZ)"
