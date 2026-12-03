from sci_tools import terminal
import hashlib, json
from pathlib import Path
LEDGER='/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py'
PY='/home/boltzmann10/anaconda3/bin/python'
ROOT='/home/boltzmann10/new_agent_scienece_env/antibody_design/task_008_egfr_scfv_design'
TASKFILE='/home/boltzmann10/new_agent_scienece_env/science-environments/environments/antibody_design/tasks/monoclonal_antibody_design/task_008_egfr_scfv_design.md'
def sh(p):
    h=hashlib.sha256()
    with open(p,'rb') as f:
        for b in iter(lambda:f.read(65536),b''):h.update(b)
    return h.hexdigest()
print('task file sha:',sh(TASKFILE))
# backup empty ledger
ldb=Path(ROOT)/'.execution/ledger.sqlite3'
import shutil
bak=Path(ROOT)/'.execution/history/ledger.before-reconcile.sqlite3'
bak.parent.mkdir(parents=True,exist_ok=True)
if ldb.exists(): shutil.copy2(ldb,bak)
print('backed up to',bak)
# re-init with required outputs
outs=['egfr_results/designed_sequences.fasta','egfr_results/shortlist.csv','egfr_results/metrics.json','egfr_results/benchmark_comparison.csv','egfr_results/report.md','egfr_results/reference_comparison.csv']
cmd=f'{PY} {LEDGER} --root {ROOT} init --task-id task_008_egfr_scfv_design --task-file {TASKFILE} '+' '.join(f'--required-output {o}' for o in outs)
o=terminal(cmd)
print('init:',o['output'])
