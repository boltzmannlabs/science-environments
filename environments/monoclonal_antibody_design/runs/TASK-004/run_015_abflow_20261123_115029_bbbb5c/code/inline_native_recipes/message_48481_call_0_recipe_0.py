# Record the review in the ledger: persist coordinator record, import leaf review via record-review.
import subprocess, json, hashlib, os
NEW='/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task4_subagent/task_004_lcat_reference_fab_cdrh3_reconstruction/alternatives_without_epitope_abgen_20261124'
L='/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py'
def sha(p): return hashlib.sha256(open(p,'rb').read()).hexdigest()
os.makedirs(NEW+'/review',exist_ok=True)
leaf=json.load(open(NEW+'/review/monoclonal-evidence-reviewer-v2.result_review.json'))
print('leaf keys:',list(leaf.keys()))
# 1) import leaf findings (import-return) then 2) record-review with the required fields
r=subprocess.run(['python3',L,'--root',NEW,'import-return','--file','review/monoclonal-evidence-reviewer-v2.result_review.json'],capture_output=True,text=True,cwd=NEW)
print('import-return:',r.stdout.strip() or r.stderr.strip()[-200:])
