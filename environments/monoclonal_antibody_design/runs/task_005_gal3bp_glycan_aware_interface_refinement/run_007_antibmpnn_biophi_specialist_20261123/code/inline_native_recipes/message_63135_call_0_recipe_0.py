import json, hashlib, subprocess, shutil
from pathlib import Path
ORIG=Path("/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task5_subagent")
REC=ORIG/"benchmark_recovery_20261126T050919Z"; RUN=REC/'run_001_antibmpnn_interface_refinement'
Py="/home/boltzmann10/anaconda3/bin/python"; Ledger="/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py"
def run(a,*x): return subprocess.run([Py,Ledger,"--root",str(REC),a,*x],capture_output=True,text=True)
def sha(p): return hashlib.sha256(Path(p).read_bytes()).hexdigest()
# create verification.json canonical (from results version) at run_001 path
src=RUN/'results/verification.json'
if src.exists() and not (RUN/'verification.json').exists(): shutil.copy2(src,RUN/'verification.json')
print("verification.json at canonical:",(RUN/'verification.json').exists())
# replace3
oldb=json.loads((REC/'research/recovery_plan.json').read_text())
oldb=next(s for s in oldb['stages'] if s['id']=='benchmark_recovery')
repb=json.loads(json.dumps(oldb)); repb['id']='benchmark_recovery_canonical'
repb['depends_on']=['verification']
repb['inputs']=[{'path':'run_001_antibmpnn_interface_refinement/verification.json','from_stage':'verification','role':'verification','sha256':sha(RUN/'verification.json')}]
repb['outputs']=[{'path':'run_001_antibmpnn_interface_refinement/report.md'}]
rp=REC/'research/rep_benchmark_recovery_canonical.json'; rp.write_text(json.dumps(repb,indent=1))
r=run('replace-stage','--stage','benchmark_recovery','--file',str(rp),'--reason','versioned replacement: canonical report path')
print('replace3',r.returncode,r.stdout.strip()[:200])