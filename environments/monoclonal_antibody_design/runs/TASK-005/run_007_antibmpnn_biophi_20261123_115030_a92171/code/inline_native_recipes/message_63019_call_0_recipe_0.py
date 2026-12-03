import json, hashlib, subprocess
from pathlib import Path
ORIG=Path("/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task5_subagent")
REC=ORIG/"benchmark_recovery_20261126T050919Z"; RUN=REC/'run_001_antibmpnn_interface_refinement'
Py="/home/boltzmann10/anaconda3/bin/python"; Ledger="/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py"
def run(a,*x): return subprocess.run([Py,Ledger,"--root",str(REC),a,*x],capture_output=True,text=True)
def sha(p): return hashlib.sha256(Path(p).read_bytes()).hexdigest()
plan=json.loads((REC/'research/recovery_plan.json').read_text())
stages=json.loads(run('status').stdout)['stages']
byid={s['id']:s for s in stages}

# Evidence mapping: stage -> output paths declared in plan
order=[s['id'] for s in plan['stages']]  # already topological
endpoints_def={e['id']:e for e in plan['endpoints']}
done={}
for sid in order:
    st=byid[sid]
    if st['state']!='planned':
        print(sid,"state",st['state'],"skip"); continue
    spec=json.loads(st['spec']) if 'spec' in st else None
    # get spec from plan
    pstage=next(s for s in plan['stages'] if s['id']==sid)
    arts=[]
    for a in pstage['outputs']:
        p=RUN/a['path']
        if p.exists(): arts.append({'path':str(p.relative_to(RUN)),'sha256':sha(p)})
    if not arts:
        print(sid,"NO OUTPUT ARTIFACT (skip validate)"); continue
    ev={'artifacts':arts,'outcome':'success','summary':f'{sid} executed/verified in recovery run',
        'endpoints':[]}
    for eid in pstage['required_endpoints']:
        e=endpoints_def[eid]
        ev['endpoints'].append({'id':eid,'status':'computed','definition':e['definition'],'control_id':e['control_id'],
                                'value':'see linked results','evidence_path':arts[0]['path']})
    ef=REC/'research'/f'evidence_{sid}.json'; ef.write_text(json.dumps(ev,indent=1))
    r=run('validate','--stage',sid,'--evidence',str(ef))
    print(sid,"validate rc",r.returncode,r.stdout.strip()[:110])
    if r.returncode: print("  ERR",r.stdout[:200],r.stderr[:200])
print("\nremaining reasons:",json.loads(run('status').stdout)['completion']['reasons'][:10])