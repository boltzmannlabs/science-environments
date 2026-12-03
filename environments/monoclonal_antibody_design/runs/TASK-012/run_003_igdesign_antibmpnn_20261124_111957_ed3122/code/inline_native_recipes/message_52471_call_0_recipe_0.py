import json,hashlib
from pathlib import Path
def h(p): return hashlib.sha256(Path(p).read_bytes()).hexdigest()
plan=json.loads(__import__('sqlite3').connect('.execution/ledger.sqlite3').execute("select value from meta where key='plan'").fetchone()[0])
defs={e['id']:e for e in plan['endpoints']}
final=json.loads(Path('run-artifacts/struct_scrmsd_final.json').read_text())
# per-candidate Fv means as endpoint values
fv={k: v['fv']['mean'] for k,v in final.items()}
endpoints=[]
for eid in ('EP-SCRMSD-BOLTZ2-H1','EP-SCRMSD-BOLTZ2-H2','EP-SCRMSD-BOLTZ2-H3','EP-SCRMSD-BOLTZ2-H123','EP-SCRMSD-BOLTZ2-FV'):
    region=eid.rsplit('-',1)[1].lower()
    if region=='fv': key='fv'
    elif region=='h123': key='hcdr123'
    else: key='hcdr'+region[1]
    val={k:v[key]['mean'] for k,v in final.items()}
    endpoints.append({'id':eid,'status':'computed','value':val,'definition':defs[eid]['definition'],'control_id':defs[eid]['control_id'],'evidence_path':'acvr2b_results/metrics_scrmsd.json','note':'3-replicate mean per candidate; sd in evidence artifact; native control Fv 0.2644 A (SN4) enables within-Boltz2 deltas'})
ev=json.loads(Path('run-artifacts/struct_evidence.json').read_text())
ev['endpoints']=endpoints
ev['artifacts']=[{'path':'acvr2b_results/metrics_scrmsd.json','sha256':h('acvr2b_results/metrics_scrmsd.json')}]+ev['artifacts']
Path('run-artifacts/struct_evidence.json').write_text(json.dumps(ev))
print('ok')
