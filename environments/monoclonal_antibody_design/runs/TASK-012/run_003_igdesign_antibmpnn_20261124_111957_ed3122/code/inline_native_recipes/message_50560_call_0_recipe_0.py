import json,hashlib
from pathlib import Path
def h(p): return hashlib.sha256(Path(p).read_bytes()).hexdigest()
import pandas as pd
d1=pd.read_csv('acvr2b_results/raw/hcdr3_igdesign_1shot_v3.csv'); d100=pd.read_csv('acvr2b_results/raw/hcdr3_igdesign_100_v3.csv')
ev={'artifacts':[{'path':p,'sha256':h(p)} for p in ('acvr2b_results/raw/hcdr3_igdesign_1shot_v3.csv','acvr2b_results/raw/hcdr3_igdesign_100_v3.csv')],
 'outcome':'success','attempt':'f4e2af021af3461e8a86974757b98c6a',
 'summary':f'IgDesign HCDR3-only generation complete: 1-shot CSV ({len(d1)} sample) + 100-sample CSV ({len(d100)} rows), seed 0, fp16 recipe, both config pkls retained. Output counts verified by wc/pandas.',
 'counts':{'one_shot':len(d1),'hundred':len(d100)},'columns':list(d100.columns)}
Path('run-artifacts/wfa_v3_evidence.json').write_text(json.dumps(ev,indent=1))
print('counts:',len(d1),len(d100),'cols:',list(d100.columns)[:8])
