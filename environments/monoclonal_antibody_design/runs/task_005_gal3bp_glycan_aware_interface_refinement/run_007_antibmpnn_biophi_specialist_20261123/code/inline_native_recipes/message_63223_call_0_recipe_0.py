import json, hashlib, subprocess
from pathlib import Path
ORIG=Path("/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task5_subagent")
REC=ORIG/"benchmark_recovery_20261126T050919Z"
Py="/home/boltzmann10/anaconda3/bin/python"; Ledger="/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py"
def run(a,*x): return subprocess.run([Py,Ledger,"--root",str(REC),a,*x],capture_output=True,text=True)
def sha(p): return hashlib.sha256(Path(p).read_bytes()).hexdigest()
def inp(rel): return {'path':str(REC/rel),'sha256':sha(REC/rel),'role':'frozen_verified_input'}
plan=json.loads((REC/'research/recovery_plan.json').read_text())
def get(sid): return next(s for s in plan['stages'] if s['id']==sid)
# replace blocked canonicals with v2 (plain verified inputs, same output count/roles, deps preserved)
specs=[]
r1=json.loads(json.dumps(get('benchmark_comparison'))); r1['id']='benchmark_comparison_canonical_v2'
r1['inputs']=[inp('results/humanness_panel.csv'),inp('results/comparability_labels.json')]
r1['outputs']=[{'path':f'run_001_antibmpnn_interface_refinement/{n}'} for n in ['benchmark_comparison.csv','metrics.json','shortlist.csv']]
specs.append(('benchmark_comparison_canonical',r1))
r2=json.loads(json.dumps(get('verification'))); r2['id']='verification_canonical_v2'
r2['inputs']=[inp('run_001_antibmpnn_interface_refinement/benchmark_comparison.csv')]
r2['outputs']=[{'path':'run_001_antibmpnn_interface_refinement/verification.json'}]
specs.append(('verification_canonical',r2))
r3=json.loads(json.dumps(get('benchmark_recovery'))); r3['id']='benchmark_recovery_canonical_v2'
r3['inputs']=[inp('run_001_antibmpnn_interface_refinement/verification.json')]
r3['outputs']=[{'path':'run_001_antibmpnn_interface_refinement/report.md'}]
specs.append(('benchmark_recovery_canonical',r3))
for oldsid,spec in specs:
    p=REC/'research'/f'rep_{spec["id"]}.json'; p.write_text(json.dumps(spec,indent=1))
    r=run('replace-stage','--stage',oldsid,'--file',str(p),'--reason','versioned correction: plain verified frozen inputs at correct paths; canonical deliverables unchanged')
    print('replace',oldsid,'->',spec['id'],r.returncode,r.stdout.strip()[:160])