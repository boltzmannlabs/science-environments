import csv
# Fix: fasta has _VH/_VL suffix per chain; candidate = base ID. Merge to one row per candidate.
rows = list(csv.DictReader(open('candidates.csv')))
merged = {}
for r in rows:
    cid = r['candidate_id'].replace('_VH','').replace('_VL','')
    if cid not in merged:
        merged[cid] = r
        merged[cid]['candidate_id'] = cid
with open('candidates.csv','w',newline='') as f:
    w = csv.DictWriter(f, fieldnames=list(rows[0].keys()))
    w.writeheader(); w.writerows(list(merged.values()))
print('candidates.csv rows:', len(merged))
# verify shortlist entries present
sl = {r['candidate_id'] for r in csv.DictReader(open('shortlist.csv'))}
print('shortlist IDs present:', sl <= set(merged))
