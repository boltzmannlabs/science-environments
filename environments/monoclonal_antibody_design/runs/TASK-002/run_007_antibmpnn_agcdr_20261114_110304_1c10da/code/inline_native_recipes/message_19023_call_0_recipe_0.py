import csv, json
rows = list(csv.DictReader(open('agcdr1_bmpnn_raw/extracted/antibmpnn_results.csv')))
LINK = 'AGGGGSGGGGSGGGS'
AG = 'FTVTVPKDLYVVEYGSNMTIECKFPVEKQLDLAALIVYWEMEDKNIIQFVHGEEDLKVQHSSYRQRARLLKDQLSLGNAALQITDVKLQDAGVYRCMISYGGADYKRITVKVNA'
cands = []
seen = set()
for i, r in enumerate(rows):
    h, l = r['heavy_chain'], r['light_chain']
    key = (h, l)
    if key in seen: continue
    seen.add(key)
    cands.append(dict(idx=i, VH=h, VL=l, scfv=h+LINK+l, antigen=AG))
    # H3/L3
    print(i, 'H3:', h[96:109], '| L3:', l[88:97])
print(len(cands), 'distinct')
json.dump(cands, open('agcdr1_eval_candidates.json','w'), indent=1)
