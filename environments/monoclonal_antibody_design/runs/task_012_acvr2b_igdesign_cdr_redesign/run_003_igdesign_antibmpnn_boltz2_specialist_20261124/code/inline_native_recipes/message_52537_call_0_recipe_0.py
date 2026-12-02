import json,hashlib
from pathlib import Path
def h(p): return hashlib.sha256(Path(p).read_bytes()).hexdigest()
plan=json.loads(__import__('sqlite3').connect('.execution/ledger.sqlite3').execute("select value from meta where key='plan'").fetchone()[0])
defs={e['id']:e for e in plan['endpoints']}
final=json.loads(Path('run-artifacts/struct_scrmsd_final.json').read_text())
endpoints=[]
regionkey={'H1':'hcdr1','H2':'hcdr2','H3':'hcdr3','H123':'hcdr123','FV':'fv'}
for eid in ('EP-SCRMSD-BOLTZ2-H1','EP-SCRMSD-BOLTZ2-H2','EP-SCRMSD-BOLTZ2-H3','EP-SCRMSD-BOLTZ2-H123','EP-SCRMSD-BOLTZ2-FV'):
    k=regionkey[eid.rsplit('-',1)[1]]
    endpoints.append({'id':eid,'status':'computed','value':{n:v[k]['mean'] for n,v in final.items()},
        'definition':defs[eid]['definition'],'control_id':defs[eid]['control_id'],
        'evidence_path':'acvr2b_results/metrics_scrmsd_v2.json',
        'note':'3-replicate mean per candidate; sd in evidence; native control Fv 0.2644 A'})
ev={'artifacts':[{'path':'acvr2b_results/raw/boltz2/MANIFEST_v2.sha256','sha256':h('acvr2b_results/raw/boltz2/MANIFEST_v2.sha256')},
                 {'path':'acvr2b_results/metrics_scrmsd_v2.json','sha256':h('acvr2b_results/metrics_scrmsd_v2.json')}],
 'outcome':'success','endpoints':endpoints,
 'summary':'STRUCT complete: 9 candidates x 3 Boltz2 replicates (27 jobs, all Success; manifests seed1/2/3). Fv scRMSD 3-seed means 0.231-0.508 A vs native control 0.264 A. Directory output carried by MANIFEST_v2.sha256 (27 files).'}
Path('run-artifacts/struct_v2_evidence.json').write_text(json.dumps(ev))
print('ok')
