import json,hashlib
from pathlib import Path
def h(p): return hashlib.sha256(Path(p).read_bytes()).hexdigest()
evc={'artifacts':[{'path':p,'sha256':h(p)} for p in ('acvr2b_results/raw/hcdr3_antibmpnn_1.csv','acvr2b_results/raw/hcdr3_antibmpnn_100.csv')],
'outcome':'success','jobs':['6b05b6586a16f64f7a9425e5 (gc=1)','6b05b668b5e9e7e2abe1d52d (gc=100)'],
'summary':'AntiBMPNN HCDR3-only cells complete: 1-shot (1 row) and 100-sample (100 rows), mask 96-103 (1-based seq-index, SN2-frozen), all samples mask-conformant with clean framework; VL untouched (chain L fixed by backend).'}
Path('run-artifacts/wfc_evidence.json').write_text(json.dumps(evc))
evd={'artifacts':[{'path':p,'sha256':h(p)} for p in ('acvr2b_results/raw/hcdr123_antibmpnn_1.csv','acvr2b_results/raw/hcdr123_antibmpnn_100.csv')],
'outcome':'success','jobs':['6b05b67a1715676d034060ae (gc=1)','6b05b68f6a16f64f7a942605 (gc=100)'],
'summary':'AntiBMPNN HCDR123 cells complete: 1-shot (1 row) and 100-sample (100 rows), mask 25-32,50-57,96-103, all mask-conformant, framework clean, VL fixed.'}
Path('run-artifacts/wfd_evidence.json').write_text(json.dumps(evd))
print('evidence written')
