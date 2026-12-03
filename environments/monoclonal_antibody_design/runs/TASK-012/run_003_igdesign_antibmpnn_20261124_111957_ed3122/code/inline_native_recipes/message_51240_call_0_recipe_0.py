import json,hashlib
from pathlib import Path
import pandas as pd
def h(p): return hashlib.sha256(Path(p).read_bytes()).hexdigest()
d1=pd.read_csv('acvr2b_results/raw/hcdr123_igdesign_1shot_v3.csv'); d100=pd.read_csv('acvr2b_results/raw/hcdr123_igdesign_100_v3.csv')
ev={'artifacts':[{'path':p,'sha256':h(p)} for p in ('acvr2b_results/raw/hcdr123_igdesign_1shot_v3.csv','acvr2b_results/raw/hcdr123_igdesign_100_v3.csv')],
'outcome':'success','attempt':'bba6cc48ebbf42838e2b77311fab3cc2',
'summary':f'IgDesign HCDR123 generation complete: 1-shot ({len(d1)}) + 100-sample ({len(d100)}) CSVs, seed 0, cols {list(d100.columns)}.'}
Path('run-artifacts/wfb_v3_evidence.json').write_text(json.dumps(ev))
print('wfb evidence; counts',len(d1),len(d100))
