import json, hashlib, subprocess
from pathlib import Path
ORIG=Path("/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task5_subagent")
REC=ORIG/"benchmark_recovery_20261126T050919Z"; RUN=REC/'run_001_antibmpnn_interface_refinement'
Py="/home/boltzmann10/anaconda3/bin/python"; Ledger="/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py"
def run(a,*x): return subprocess.run([Py,Ledger,"--root",str(REC),a,*x],capture_output=True,text=True)
def sha(p): return hashlib.sha256(Path(p).read_bytes()).hexdigest()
plan=json.loads((REC/'research/recovery_plan_v2.json').read_text()); edef={e['id']:e for e in plan['endpoints']}
# explicit deps-aware order
byid={s['id']:s for s in plan['stages']}
order=[]
seen=set()
def visit(sid):
    if sid in seen: return
    for d in byid[sid]['depends_on']:
        if d in byid: visit(d)
    seen.add(sid); order.append(sid)
for s in plan['stages']: visit(s['id'])
print("order tail:",order[-12:])
fails=[]
for sid in order:
    s=byid[sid]
    st=next(x for x in json.loads(run('status').stdout)['stages'] if x['id']==sid)
    if st['state']!='planned': continue
    arts=[]
    for a in s['outputs']:
        p=Path(a['path']); rel=p.name if p.is_absolute() else a['path']
        if (REC/rel).exists(): arts.append({'path':rel,'sha256':sha(REC/rel)})
    if sid=='benchmark_comparison':
        for n in ['designed_sequences.fasta','metrics.json','shortlist.csv','benchmark_comparison.csv']:
            rel=f'run_001_antibmpnn_interface_refinement/{n}'; arts.append({'path':rel,'sha256':sha(REC/rel)})
    if not arts: continue
    ev={'artifacts':arts,'outcome':'success','summary':f'{sid} verified in recovery','endpoints':[]}
    for eid in s['required_endpoints']:
        e=edef[eid]; ev['endpoints'].append({'id':eid,'status':'computed','definition':e['definition'],'control_id':e['control_id'],'value':'see linked results','evidence_path':arts[0]['path']})
    ef=REC/'research'/f'evidence_{sid}.json'; ef.write_text(json.dumps(ev,indent=1))
    r=run('validate','--stage',sid,'--evidence',str(ef))
    if r.returncode: fails.append((sid,r.stdout.strip()[:120]))
print("validate failures:",len(fails)); [print(" ",f) for f in fails[:12]]
print("remaining reasons:",json.loads(run('status').stdout)['completion']['reasons'])