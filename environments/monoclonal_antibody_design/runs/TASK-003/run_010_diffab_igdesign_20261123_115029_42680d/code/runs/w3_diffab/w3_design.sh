#!/bin/bash
# W3.design - local DiffAb codesign_multicdrs [H_CDR3, L_CDR3] on stage-0 complex
set -x
REPO=/home/boltzmann10/Dileep_kumar/Rabies/design_setup/tool_repos/diffab
RUN=/home/boltzmann10/MONOCLONAL_SUBAGENT/fresh_mab_campaign_20261120T071458Z/task_003_pd1_framework_guided_cdr_design/runs/W3_diffab
PY=/home/boltzmann10/anaconda3/envs/diffab/bin/python

# GPU peak sampler (stops when the marker file disappears)
rm -f "$RUN/logs/.gpu_monitor_on"
touch "$RUN/logs/.gpu_monitor_on"
( while [ -f "$RUN/logs/.gpu_monitor_on" ]; do
    nvidia-smi --query-gpu=memory.used,utilization.gpu --format=csv,noheader >> "$RUN/logs/gpu_peak.log"
    sleep 2
  done ) &

cd "$REPO"
$PY design_pdb.py "$RUN/inputs/stage0_complex.pdb" \
    --heavy H --light L \
    -c "$RUN/inputs/w3_h3l3_codesign.yml" \
    -o "$RUN/out_h3l3_n32" \
    -s 20261120 -b 8 -t h3l3 \
    > "$RUN/logs/design_run.log" 2>&1
DESIGN_EXIT=$?

rm -f "$RUN/logs/.gpu_monitor_on"
echo "design_exit=$DESIGN_EXIT"
nvidia-smi --query-gpu=memory.used,utilization.gpu --format=csv,noheader > "$RUN/logs/gpu_post.txt"
free -h > "$RUN/logs/free_post.txt"
exit $DESIGN_EXIT
