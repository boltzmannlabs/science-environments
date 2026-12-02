import json, sqlite3
db=sqlite3.connect('.execution/ledger.sqlite3')
spec=json.loads(db.execute("select spec from stages where id='SN2_antibmpnn_mask_gate'").fetchone()[0])
s=dict(spec); s['id']='SN2_antibmpnn_mask_gate_v2'; s['version']=s['version']+'+fix1-unblock'
outs=[]
for o in s['outputs']:
    o=dict(o); p=o['path']
    o['path']=p.replace('.json','_v2.json') if p.endswith('.json') else p+'_v2'
    outs.append(o)
s['outputs']=outs
from pathlib import Path
Path('run-artifacts/replacements/SN2_v2.json').write_text(json.dumps(s))
print(s['id'],'outputs',[o['path'] for o in s['outputs']])
