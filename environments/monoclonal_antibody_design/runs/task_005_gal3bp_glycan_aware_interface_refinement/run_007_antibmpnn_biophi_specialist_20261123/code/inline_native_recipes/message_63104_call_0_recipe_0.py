import json, hashlib, subprocess
from pathlib import Path
ORIG=Path("/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task5_subagent")
REC=ORIG/"benchmark_recovery_20261126T050919Z"
Py="/home/boltzmann10/anaconda3/bin/python"; Ledger="/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py"
def run(a,*x): return subprocess.run([Py,Ledger,"--root",str(REC),a,*x],capture_output=True,text=True)
def sha(p): return hashlib.sha256(Path(p).read_bytes()).hexdigest()
plan=json.loads((REC/'research/recovery_plan.json').read_text())
def get_spec(sid): return next(s for s in plan['stages'] if s['id']==sid)
# verification_canonical: preserve original depends_on ['benchmark_comparison'] but resolved to replacement? resolved_stage maps to replacement via superseded_by, so keep original dep id
oldv=get_spec('verification')
repv=json.loads(json.dumps(oldv)); repv['id']='verification_canonical'
repv['depends_on']=['benchmark_comparison']  # original dependency; resolves to canonical replacement
repv['inputs']=[{'path':'run_001_antibmpnn_interface_refinement/benchmark_comparison.csv','from_stage':'benchmark_comparison_canonical','role':'comparison','sha256':sha(REC/'run_001_antibmpnn_interface_refinement/benchmark_comparison.csv')}]
repv['outputs']=[{'path':f'run_001_antibmpnn_interface_refinement/{n}'} for n in ['designed_sequences.fasta','metrics.json','shortlist.csv','benchmark_comparison.csv','report.md']]
rp=REC/'research/rep_verification_canonical.json'; rp.write_text(json.dumps(repv,indent=1))
r=run('replace-stage','--stage','verification','--file',str(rp),'--reason','versioned replacement: validate five canonical deliverables at exact required paths; dependency preserved via superseded-stage resolution')
print('replace2 retry',r.returncode,r.stdout.strip()[:250])
# benchmark_recovery_canonical
oldb=get_spec('benchmark_recovery'); repb=json.loads(json.dumps(oldb)); repb['id']='benchmark_recovery_canonical'
repb['depends_on']=['verification']  # original dep
repb['inputs']=[{'path':'run_001_antibmpnn_interface_refinement/metrics.json','from_stage':'verification_canonical','role':'metrics','sha256':sha(REC/'run_001_antibmpnn_interface_refinement/metrics.json')}]
repb['outputs']=[{'path':'run_001_antibmpnn_interface_refinement/report.md'}]
rp2=REC/'research/rep_benchmark_recovery_canonical.json'; rp2.write_text(json.dumps(repb,indent=1))
r=run('replace-stage','--stage','benchmark_recovery','--file',str(rp2),'--reason','versioned replacement: canonical report path; dependency preserved')
print('replace3 retry',r.returncode,r.stdout.strip()[:250])