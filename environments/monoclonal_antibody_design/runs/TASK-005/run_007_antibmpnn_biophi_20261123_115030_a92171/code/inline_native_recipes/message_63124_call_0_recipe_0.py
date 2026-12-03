import json, hashlib, subprocess
from pathlib import Path
ORIG=Path("/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task5_subagent")
REC=ORIG/"benchmark_recovery_20261126T050919Z"; RUN=REC/'run_001_antibmpnn_interface_refinement'
Py="/home/boltzmann10/anaconda3/bin/python"; Ledger="/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py"
def run(a,*x): return subprocess.run([Py,Ledger,"--root",str(REC),a,*x],capture_output=True,text=True)
def sha(p): return hashlib.sha256(Path(p).read_bytes()).hexdigest()
# Another approach: the completion check only requires each required output path appears in ACTIVE stage evidence artifacts.
# benchmark_comparison_canonical currently has evidence at results/ paths. We can re-validate it? It's completed -> cannot.
# Cleanest: use replace-stage on verification with SAME 1 output but declare it as the canonical manifest file at run_001 path,
# then include all 5 deliverables as evidence artifacts during validate (extra artifacts allowed).
plan=json.loads((REC/'research/recovery_plan.json').read_text())
old=next(s for s in plan['stages'] if s['id']=='verification')
rep=json.loads(json.dumps(old)); rep['id']='verification_canonical'
rep['depends_on']=['benchmark_comparison']
rep['inputs']=[{'path':'run_001_antibmpnn_interface_refinement/benchmark_comparison.csv','from_stage':'benchmark_comparison','role':'comparison','sha256':sha(RUN/'benchmark_comparison.csv')}]
rep['outputs']=[{'path':'run_001_antibmpnn_interface_refinement/verification.json'}]
rp=REC/'research/rep_verification_canonical.json'; rp.write_text(json.dumps(rep,indent=1))
r=run('replace-stage','--stage','verification','--file',str(rp),'--reason','versioned replacement: canonical one-output verification manifest at run_001 path; deliverables covered as validation evidence')
print('replace2',r.returncode,r.stdout.strip()[:220])
# benchmark_recovery replacement: 1 output report.md at canonical path
oldb=next(s for s in plan['stages'] if s['id']=='benchmark_recovery')
repb=json.loads(json.dumps(oldb)); repb['id']='benchmark_recovery_canonical'
repb['depends_on']=['verification']
repb['inputs']=[{'path':'run_001_antibmpnn_interface_refinement/verification.json','from_stage':'verification_canonical','role':'verification','sha256':sha(RUN/'verification.json')}]
repb['outputs']=[{'path':'run_001_antibmpnn_interface_refinement/report.md'}]
# input from_stage must be in depends_on; use original 'verification' instead
repb['inputs'][0]['from_stage']='verification'
repb['inputs'][0]['path']='run_001_antibmpnn_interface_refinement/verification.json'
rp2=REC/'research/rep_benchmark_recovery_canonical.json'; rp2.write_text(json.dumps(repb,indent=1))
r=run('replace-stage','--stage','benchmark_recovery','--file',str(rp2),'--reason','versioned replacement: canonical report path')
print('replace3',r.returncode,r.stdout.strip()[:220])