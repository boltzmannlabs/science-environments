# Build shortlist VH sequences for the 9 structural candidates (IgDesign hcdr3 x3 + AntiBMPNN hcdr3 x3 + AntiBMPNN hcdr123 x3)
import csv, json
from pathlib import Path
import sys
sys.path.insert(0,'code')
import integrity_v2
NATIVE_VH=integrity_v2.NATIVE_VH
MASKS={'hcdr1':(24,31),'hcdr2':(49,56),'hcdr3':(95,102)}
rows=list(csv.DictReader(open('acvr2b_results/shortlist_v3.csv')))
out={}
for r in rows:
    vh=NATIVE_VH
    for k,(a,b) in MASKS.items():
        v=r.get(f'cdr_{k}') or ''
        if v: vh=vh[:a]+v+vh[b+1:]
    out[r['candidate_id']]=vh
Path('run-artifacts/struct_candidates.json').write_text(json.dumps(out,indent=1))
for k,v in out.items(): print(k, len(v), v[92:106])
