import json
base = '/home/boltzmann10/.sci/workspace/outputs'
d = json.load(open(f'{base}/candidates_processed.json'))
h3, h123 = d['h3'], d['h123']

# HCDR3-only: top distinct HCDR3 sequences by aar then score
seen = set(); top_h3 = []
for r in sorted(h3, key=lambda r: (-r['aar_h3'], -r['bmpnn_score'])):
    if r['hcdr3'] not in seen:
        seen.add(r['hcdr3']); top_h3.append(r)
    if len(top_h3) == 3: break

# HCDR123: top distinct (H1,H2,H3) combos by summed aar then score
seen = set(); top_h123 = []
for r in sorted(h123, key=lambda r: (-(r['aar_h1']+r['aar_h2']+r['aar_h3']), -r['bmpnn_score'])):
    key = (r['hcdr1'], r['hcdr2'], r['hcdr3'])
    if key not in seen:
        seen.add(key); top_h123.append(r)
    if len(top_h123) == 3: break

print("Selected for structure evaluation:")
for r in top_h3:
    print(f"  HCDR3_only s{r['sample']:03d} aar_h3={r['aar_h3']:.3f} H3={r['hcdr3']}")
for r in top_h123:
    print(f"  HCDR123 s{r['sample']:03d} aar=({r['aar_h1']:.2f},{r['aar_h2']:.2f},{r['aar_h3']:.2f}) CDRs={r['hcdr1']}/{r['hcdr2']}/{r['hcdr3']}")

selection = {'reference': {'vh': h3[0]['vh'], 'vl': h3[0]['vl'], 'note': 'native from 5I5K (all CDRs native)'},
             'top_h3': top_h3, 'top_h123': top_h123}
json.dump(selection, open(f'{base}/structure_selection.json','w'), indent=1)
print(f"\nSaved {base}/structure_selection.json")
print("Total Boltz2 jobs to run: 1 reference + 3 + 3 = 7")
