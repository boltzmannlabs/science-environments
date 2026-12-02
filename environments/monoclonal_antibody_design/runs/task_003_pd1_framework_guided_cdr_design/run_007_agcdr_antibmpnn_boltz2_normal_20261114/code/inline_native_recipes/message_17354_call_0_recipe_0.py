import csv, json
rows = list(csv.DictReader(open('/home/boltzmann10/.sci/workspace/outputs/antibmpnn/antibmpnn_results.csv')))
panel = json.load(open('inputs/pd1_panel_published.json'))['panel']
ref_vl = panel['Anti-PD1-H965']['VL']
ref_vh = panel['Anti-PD1-H965']['VH']
from collections import Counter
cys_pos = Counter()
for r in rows:
    vl, vh = r['light_chain'].strip(), r['heavy_chain'].strip()
    for p in range(len(vl)):
        if vl[p]=='C' and ref_vl[p]!='C': cys_pos[p+1]+=1
    for p in range(len(vh)):
        if vh[p]=='C' and ref_vh[p]!='C': cys_pos[p+1]+=1
print('novel Cys positions (1-based) across 40 rows:', dict(cys_pos))
# where are they relative to mask?
print('L mask: 24-34,50-56,89-98 | H mask: 26-32,52-57,99-106')
# L3 content rows 0-3
for r in rows[:4]:
    print('L3:', r['light_chain'].strip()[88:98], '| H3:', r['heavy_chain'].strip()[97:106])
# also inspect parsed_pdbs numbering
import itertools
for line in itertools.islice(open('/home/boltzmann10/.sci/workspace/outputs/antibmpnn/antibmpnn_artifacts/parsed_pdbs.jsonl'),1):
    d=json.loads(line); print('parsed keys:', list(d.keys())[:10])
