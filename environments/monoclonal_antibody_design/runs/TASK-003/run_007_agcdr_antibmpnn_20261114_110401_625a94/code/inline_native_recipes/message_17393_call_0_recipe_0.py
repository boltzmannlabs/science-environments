# quick Cys + diversity scan of round 2
import csv, json
from collections import Counter
rows = list(csv.DictReader(open('/home/boltzmann10/.sci/workspace/outputs/antibmpnn2/antibmpnn_results.csv')))
panel = json.load(open('inputs/pd1_panel_published.json'))['panel']
ref = panel['Anti-PD1-H965']
cys_rows = 0
h3s, l3s = Counter(), Counter()
for r in rows:
    vh, vl = r['heavy_chain'].strip(), r['light_chain'].strip()
    h3 = vh[97:106]; l3 = vl[88:98]
    h3s[h3] += 1; l3s[l3] += 1
    cdr_all = vh[25:32]+vh[51:57]+h3+vl[23:34]+vl[49:56]+l3
    if 'C' in cdr_all: cys_rows += 1
print('rows:', len(rows), '| rows with Cys in any CDR:', cys_rows)
print('unique H3:', len(h3s), '| unique L3:', len(l3s))
print('top H3s:', h3s.most_common(5))
print('top L3s:', l3s.most_common(5))
