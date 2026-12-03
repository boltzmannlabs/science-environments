import textwrap, json
from pathlib import Path
root = Path('/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task3_subagent/task_003_pd1_framework_guided_cdr_design/run_004_diffab_igdesign_comparison')
runs = root/'runs'; runs.mkdir(exist_ok=True)
LOCK='/home/boltzmann10/MONOCLONAL_SUBAGENT/shared_gpu_stage.lock'

# ---------- d1_run.sh : DiffAb arm (frozen w3 recipe, new seed, run004 paths, flock) ----------
d1 = f'''#!/bin/bash
# G1.D1 DiffAb codesign [H_CDR3,L_CDR3] - frozen argv from w3_design.sh 8fcf3731; seed 20261123 (COND-5)
set -x
REPO=/home/boltzmann10/Dileep_kumar/Rabies/design_setup/tool_repos/diffab
RUN={root}/runs
PY=/home/boltzmann10/anaconda3/envs/diffab/bin/python
mkdir -p "$RUN/logs"
rm -f "$RUN/logs/.gpu_monitor_on"; touch "$RUN/logs/.gpu_monitor_on"
( while [ -f "$RUN/logs/.gpu_monitor_on" ]; do
    nvidia-smi --query-gpu=memory.used,utilization.gpu --format=csv,noheader >> "$RUN/logs/d1_gpu_peak.log"
    sleep 2
  done ) &
cd "$REPO"
flock -n -E 75 {LOCK} -c "$PY design_pdb.py '$RUN/inputs/stage0_complex.pdb' --heavy H --light L -c '$RUN/inputs/w3_h3l3_codesign.yml' -o '$RUN/out_h3l3_n32' -s 20261123 -b 8 -t h3l3 > '$RUN/logs/d1_design_run.log' 2>&1"
DESIGN_EXIT=$?
rm -f "$RUN/logs/.gpu_monitor_on"
echo "design_exit=$DESIGN_EXIT"
exit $DESIGN_EXIT
'''
(runs/'d1_run.sh').write_text(d1)

# ---------- d2: IgDesign driver copy with ONLY RUN constant changed (COND-6) ----------
src = Path('/home/boltzmann10/MONOCLONAL_SUBAGENT/fresh_mab_campaign_20261120T071458Z/task_003_pd1_framework_guided_cdr_design/runs/W2_igdesign/w2_design_driver.py').read_text()
old = 'RUN = "/home/boltzmann10/MONOCLONAL_SUBAGENT/fresh_mab_campaign_20261120T071458Z/task_003_pd1_framework_guided_cdr_design/runs/W2_igdesign"'
new = f'RUN = "{root}/runs/W2"'
assert src.count(old) == 1
mod = src.replace(old, new)
w2dir = runs/'W2'; w2dir.mkdir(parents=True, exist_ok=True)
(w2dir/'w2_design_driver_run004.py').write_text(mod)
# diff record
import difflib
diff = list(difflib.unified_diff(src.splitlines(), mod.splitlines(), lineterm=''))
(w2dir/'driver_diff.patch').write_text('\n'.join(diff)+'\n')
d2 = f'''#!/bin/bash
# G1.D2 IgDesign fp16 (COND-6: run004 driver copy, RUN constant only; seeds 2000..2031 kept)
set -x
RUN={root}/runs/W2
PY=/home/boltzmann10/anaconda3/envs/igdesign/bin/python
mkdir -p "$RUN/inputs" "$RUN/outputs" "$RUN/logs"
cp -n {root}/inputs/stage0_complex.pdb "$RUN/inputs/stage0_complex.pdb"
flock -n -E 75 {LOCK} -c "$PY '$RUN/w2_design_driver_run004.py' > '$RUN/logs/d2_design_run.log' 2>&1"
exit $?
'''
(runs/'d2_run.sh').write_text(d2)
print('d1/d2 written; diff lines:', len(diff))
for l in diff[:12]: print(l)