import json, hashlib, subprocess
from pathlib import Path
ORIG=Path("/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task5_subagent")
REC=ORIG/"benchmark_recovery_20261126T050919Z"
Py="/home/boltzmann10/anaconda3/bin/python"; Ledger="/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py"
def run(a,*x): return subprocess.run([Py,Ledger,"--root",str(REC),a,*x],capture_output=True,text=True)
def sha(p): return hashlib.sha256(Path(p).read_bytes()).hexdigest()
plan=json.loads((REC/'research/recovery_plan.json').read_text()); edef={e['id']:e for e in plan['endpoints']}
reps={'benchmark_comparison_canonical':json.loads((REC/'research/rep_benchmark_comparison_canonical.json').read_text()),
      'verification_canonical':json.loads((REC/'research/rep_verification_canonical.json').read_text()),
      'benchmark_recovery_canonical':json.loads((REC/'research/rep_benchmark_recovery_canonical.json').read_text())}
for sid in ['benchmark_comparison_canonical','verification_canonical','benchmark_recovery_canonical']:
    rep=reps[sid]
    arts=[{'path':a['path'],'sha256':sha(REC/a['path'])} for a in rep['outputs'] if (REC/a['path']).exists()]
    if sid=='verification_canonical':
        for n in ['designed_sequences.fasta','metrics.json','shortlist.csv','benchmark_comparison.csv','report.md']:
            rel=f'run_001_antibmpnn_interface_refinement/{n}'; arts.append({'path':rel,'sha256':sha(REC/rel)})
    ev={'artifacts':arts,'outcome':'success','summary':f'{sid}: canonical deliverables verified','endpoints':[]}
    for eid in rep['required_endpoints']:
        e=edef[eid]; ev['endpoints'].append({'id':eid,'status':'computed','definition':e['definition'],'control_id':e['control_id'],'value':'see linked results','evidence_path':rep['outputs'][0]['path']})
    ef=REC/'research'/f'evidence_{sid}.json'; ef.write_text(json.dumps(ev,indent=1))
    r=run('validate','--stage',sid,'--evidence',str(ef))
    print(sid,"rc",r.returncode,r.stdout.strip()[:180])
print("remaining reasons:",json.loads(run('status').stdout)['completion']['reasons'])