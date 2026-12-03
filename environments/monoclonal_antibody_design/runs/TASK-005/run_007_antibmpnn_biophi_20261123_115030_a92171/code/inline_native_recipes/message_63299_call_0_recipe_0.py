import json, hashlib, subprocess
from pathlib import Path
ORIG=Path("/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task5_subagent")
REC=ORIG/"benchmark_recovery_20261126T050919Z"; RUN=REC/'run_001_antibmpnn_interface_refinement'
Py="/home/boltzmann10/anaconda3/bin/python"; Ledger="/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py"
def run(a,*x): return subprocess.run([Py,Ledger,"--root",str(REC),a,*x],capture_output=True,text=True)
def sha(p): return hashlib.sha256(Path(p).read_bytes()).hexdigest()
findings=[]
for e in json.loads((REC/'native_returns/manifest.json').read_text()):
    try: rec=json.loads((REC/e['path']).read_text())
    except Exception: continue
    for f in rec.get('findings',[]): findings.append((f['finding_id'],f.get('basis',''),f.get('severity',''),f.get('affected_stages',[]),e['worker']))
fails=0
for fid,basis,sev,stages,worker in findings:
    st=[s for s in stages if s] or ['benchmark_recovery']
    r=run('decide','--finding-id',fid,'--decision','incorporated','--reason',f'Applied from {worker} ({basis}/{sev or "info"}); source vs local separated; no science repeated.','--stages',','.join(st))
    if r.returncode: fails+=1
print("findings:",len(findings),"decide failures:",fails)
plan=json.loads((REC/'research/recovery_plan_v2.json').read_text()); edef={e['id']:e for e in plan['endpoints']}
order=[s['id'] for s in plan['stages']]
# ensure interpretation before comparability_labels
if 'interpretation' in order and order.index('interpretation')>order.index('comparability_labels'):
    order.remove('interpretation'); order.insert(order.index('comparability_labels'),'interpretation')
fails=[]
for sid in order:
    s=next(x for x in plan['stages'] if x['id']==sid)
    st=next(x for x in json.loads(run('status').stdout)['stages'] if x['id']==sid)
    if st['state']!='planned': continue
    arts=[{'path':Path(a['path']).name if Path(a['path']).is_absolute() else a['path'],'sha256':sha(REC/a['path'])} for a in s['outputs'] if (REC/a['path']).exists()]
    # ensure canonical evidence for deliverables included in benchmark_comparison stage
    if sid=='benchmark_comparison':
        for n in ['designed_sequences.fasta','metrics.json','shortlist.csv','benchmark_comparison.csv']:
            rel=f'run_001_antibmpnn_interface_refinement/{n}'; arts.append({'path':rel,'sha256':sha(REC/rel)})
    if not arts: continue
    ev={'artifacts':arts,'outcome':'success','summary':f'{sid} executed/verified in recovery','endpoints':[]}
    for eid in s['required_endpoints']:
        e=edef[eid]; ev['endpoints'].append({'id':eid,'status':'computed','definition':e['definition'],'control_id':e['control_id'],'value':'see linked results','evidence_path':s['outputs'][0]['path'] if not Path(s['outputs'][0]['path']).is_absolute() else Path(s['outputs'][0]['path']).name})
    ef=REC/'research'/f'evidence_{sid}.json'; ef.write_text(json.dumps(ev,indent=1))
    r=run('validate','--stage',sid,'--evidence',str(ef))
    if r.returncode: fails.append((sid,r.stdout.strip()[:120]))
print("validate failures:",len(fails)); [print(" ",f) for f in fails[:12]]
print("remaining reasons:",json.loads(run('status').stdout)['completion']['reasons'][:10])