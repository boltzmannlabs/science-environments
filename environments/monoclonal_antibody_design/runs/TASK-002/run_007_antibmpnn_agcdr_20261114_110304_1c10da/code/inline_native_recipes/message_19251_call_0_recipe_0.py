import json, csv, glob, os
m = json.load(open('pd1_results/metrics.json'))
out = []
def add(cid, lane, status, note=''):
    out.append(dict(candidate_id=cid, lane=lane, status=status, note=note))
# shortlist entries (5 passed gates) from shortlist.csv
sl = list(csv.DictReader(open('pd1_results/shortlist.csv')))
sl_ids = {r['candidate_id'] for r in sl}
for r in sl:
    add(r['candidate_id'], r.get('pool_tag',''), 'evaluated', f"rank {r['rank']}, gates {r['gates']}, ipTM VH {r['iptm_PD1_VH']}")
for f in ['raw/antibmpnn_fv_round1.csv','raw/antibmpnn_fv_round2.csv','raw/antibmpnn_agcdr.csv']:
    if os.path.exists(f):
        rows = list(csv.DictReader(open(f)))
        for i, r in enumerate(rows):
            cid = f"PD1T3-{len(out)+1:03d}"  # synthetic; check pool tags first
        # fall back: record as pool rows
        add(os.path.basename(f), 'antibmpnn_pool', 'generated_not_gated', f'{len(rows)} rows')
for f in ['raw/rf_antibody_mpnn_set0.csv','raw/rf_antibody_mpnn_set1.csv']:
    if os.path.exists(f):
        rows = list(csv.DictReader(open(f)))
        add(os.path.basename(f), 'rf_antibody', 'generated_zero_passed', f'{len(rows)} rows, framework/junction edits vs locked template')
with open('candidates.csv','w',newline='') as f:
    w = csv.DictWriter(f, fieldnames=['candidate_id','lane','status','note'])
    w.writeheader(); w.writerows(out)
print('candidates.csv:', len(out), 'rows')
