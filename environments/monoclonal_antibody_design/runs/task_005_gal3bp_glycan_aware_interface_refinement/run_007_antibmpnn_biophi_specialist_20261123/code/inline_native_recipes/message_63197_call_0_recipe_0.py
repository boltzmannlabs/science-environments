import json, hashlib, subprocess
from pathlib import Path
ORIG=Path("/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task5_subagent")
REC=ORIG/"benchmark_recovery_20261126T050919Z"; RUN=REC/'run_001_antibmpnn_interface_refinement'
Py="/home/boltzmann10/anaconda3/bin/python"; Ledger="/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py"
def run(a,*x): return subprocess.run([Py,Ledger,"--root",str(REC),a,*x],capture_output=True,text=True)
def sha(p): return hashlib.sha256(Path(p).read_bytes()).hexdigest()
def inp(rel): return {'path':str(REC/rel),'sha256':sha(REC/rel),'role':'frozen_verified_input'}
# NEW replacement IDs (v2) with plain verified inputs; keep depends_on original stage IDs
plan=json.loads((REC/'research/recovery_plan.json').read_text())
def get(sid): return next(s for s in plan['stages'] if s['id']==sid)
r1=json.loads(json.dumps(get('benchmark_comparison'))); r1['id']='benchmark_comparison_canonical_v2'
r1['depends_on']=['sequence_quality','comparability_labels','evaluation']
r1['inputs']=[inp('results/humanness_panel.csv'),inp('results/comparability_labels.json')]
r1['outputs']=[{'path':f'run_001_antibmpnn_interface_refinement/{n}'} for n in ['benchmark_comparison.csv','metrics.json','shortlist.csv']]
# But original must be failed/blocked to replace; benchmark_comparison is blocked already, but has superseded_by set -> replace rejects superseded. Use the planned canonical stage? 'planned' not allowed.
# Instead: invalidate benchmark_comparison_canonical (planned -> can't invalidate). Check states
for sid in ['benchmark_comparison','benchmark_comparison_canonical']:
    st=next(x for x in json.loads(run('status').stdout)['stages'] if x['id']==sid)
    print(sid,st['state'],st.get('superseded_by'))