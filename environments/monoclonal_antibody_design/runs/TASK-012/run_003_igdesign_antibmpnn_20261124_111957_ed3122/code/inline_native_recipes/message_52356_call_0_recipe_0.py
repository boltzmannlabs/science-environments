import json,hashlib
from pathlib import Path
def h(p): return hashlib.sha256(Path(p).read_bytes()).hexdigest()
ev={'artifacts':[{'path':'run-artifacts/struct_scrmsd_final.json','sha256':h('run-artifacts/struct_scrmsd_final.json')}],
'outcome':'success',
'summary':'STRUCT complete: 9 shortlisted candidates x 3 Boltz2 replicate predictions (27 jobs, all terminal Success; manifests struct_submissions_seed1/2/3.json). scRMSD backbone N/CA/C/O after framework Kabsch vs raw 5NGV: Fv 0.231-0.508 A (3-seed mean), native control 0.264 A; within-Boltz2 deltas -0.03 to +0.24 A. Cross-predictor rows remain context-only.',
'jobs':{'seed1':'run-artifacts/struct_submissions_seed1.json','seed2':'run-artifacts/struct_submissions_seed2.json','seed3':'run-artifacts/struct_submissions_seed3.json'},
'selection':'top-3 per cell by generator score (pre-declared, metric-agnostic)'}
Path('run-artifacts/struct_evidence.json').write_text(json.dumps(ev))
print('ok')
