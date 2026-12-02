import json,sqlite3,hashlib
from pathlib import Path
db=sqlite3.connect('.execution/ledger.sqlite3')
spec=json.loads(db.execute("select spec from stages where id='STRUCT_boltz2'").fetchone()[0])
s=dict(spec); s['id']='STRUCT_boltz2_v2'; s['version']=s['version']+'+fix1-file-outputs'
s['outputs']=[{'path':'acvr2b_results/raw/boltz2/MANIFEST.sha256','role':'structural_predictions_manifest'},
              {'path':'acvr2b_results/metrics_scrmsd.json','role':'scrmsd_metrics'}]
Path('run-artifacts/replacements/STRUCT_v2.json').write_text(json.dumps(s))
print('replacement built')
