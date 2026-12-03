import json, csv
pool = json.load(open('antibmpnn_pool.json'))
rf = json.load(open('rf_antibody_pool.json'))
sl = list(csv.DictReader(open('pd1_results/shortlist.csv')))
sl_ids = {r['candidate_id'] for r in sl}
# designed_sequences.fasta headers give the true candidate IDs
ids = []
for line in open('designed_sequences.fasta'):
    if line.startswith('>'):
        ids.append(line[1:].split('|')[0])
tracks = {}
for line in open('designed_sequences.fasta'):
    if line.startswith('>'):
        parts = line[1:].strip().split('|')
        cur = parts[0]; tracks[cur] = parts[2].split('=')[1] if len(parts)>2 and '=' in parts[2] else ''
print('fasta IDs:', len(ids), 'first:', ids[:3], 'last:', ids[-2:])
sl_map = {r['candidate_id']: r for r in sl}
rows = []
for cid in ids:
    s = sl_map.get(cid)
    if s:
        rows.append(dict(candidate_id=cid, lane=s['pool_tag'], status='evaluated_shortlisted',
                         H3=s['H3'], L3=s['L3'], gates=s['gates'], iptm_PD1_VH=s['iptm_PD1_VH'],
                         iptm_PD1_VL=s['iptm_PD1_VL'], note=f"shortlist rank {s['rank']}"))
    else:
        rows.append(dict(candidate_id=cid, lane=tracks.get(cid,''), status='generated_not_shortlisted',
                         H3='', L3='', gates='', iptm_PD1_VH='', iptm_PD1_VL='',
                         note='generated; not promoted to shortlist (gates/selection)'))
# rf pool: 40 dropped
for d in rf['dropped']:
    rows.append(dict(candidate_id=f"rfantibody_{d[0]}", lane='rf_antibody', status='excluded_length_framework',
                     H3='', L3='', gates='FAIL', iptm_PD1_VH='', iptm_PD1_VL='',
                     note=d[1] if len(d)>1 else ''))
with open('candidates.csv','w',newline='') as f:
    w = csv.DictWriter(f, fieldnames=list(rows[0].keys()))
    w.writeheader(); w.writerows(rows)
print('candidates.csv rows:', len(rows))
print('status counts:', {s: sum(1 for r in rows if r['status']==s) for s in {r['status'] for r in rows}})
