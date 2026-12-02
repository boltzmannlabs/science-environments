import json, hashlib, subprocess
from pathlib import Path
ORIG=Path("/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task5_subagent")
REC=ORIG/"benchmark_recovery_20261126T050919Z"
Py="/home/boltzmann10/anaconda3/bin/python"; Ledger="/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py"
def run(a,*x): return subprocess.run([Py,Ledger,"--root",str(REC),a,*x],capture_output=True,text=True)
r=run('block','--stage','benchmark_comparison_canonical','--reason','planned canonical stage declared from_stage inputs at wrong path; replace with plain verified inputs')
print('block canonical:',r.returncode,r.stdout.strip()[:160])
r=run('block','--stage','verification_canonical','--reason','downstream of canonical comparison path correction')
print('block verification canonical:',r.returncode,r.stdout.strip()[:160])
r=run('block','--stage','benchmark_recovery_canonical','--reason','downstream of canonical comparison path correction')
print('block recovery canonical:',r.returncode,r.stdout.strip()[:160])