import json, csv
# candidates.csv from the two candidate CSVs + per-candidate metrics + frozen shortlists
rows_out = []
for tag, f in [('abflow_1shot_seed2023','raw/abflow_1shot_seed2023__candidates.csv'),
               ('abflow_g30_seed20261114','raw/abflow_g30_seed20261114__candidates.csv')]:
    cands = list(csv.DictReader(open(f)))
    mets = {m['candidate_id']: m for m in json.load(open(f'raw/{tag}__metrics_per_candidate.json'))}
    frozen = list(csv.DictReader(open(f'raw/{tag}__shortlist_frozen.csv')))
    frz_ids = {r['candidate_id'] for r in frozen} if frozen and 'candidate_id' in frozen[0] else set()
    for c in cands:
        mid = c['candidate_id']
        m = mets.get(mid, {})
        rows_out.append(dict(candidate_id=f"{tag}__{mid}", lane=tag,
                             status='shortlisted_frozen' if mid in frz_ids else 'generated',
                             pmets=round(float(c['pmets']),4),
                             aar_h3=round(m.get('AAR H3',0),4) if m else '',
                             caar_h3=round(m.get('CAAR H3',0),4) if m else '',
                             rmsd_cdrh3_aligned_A=round(m.get('RMSD(CA) CDRH3 aligned',0),3) if m else '',
                             frozen_rank=m.get('frozen_rank','') if m else ''))
with open('candidates.csv','w',newline='') as f:
    w=csv.DictWriter(f, fieldnames=list(rows_out[0].keys())); w.writeheader(); w.writerows(rows_out)
print('candidates:', len(rows_out), '| frozen:', sum(1 for r in rows_out if r['status']=='shortlisted_frozen'))

# sequences.fasta: chain records with lane tags (keep existing designed_sequences.fasta; add task-level one)
import os
n=0
with open('sequences.fasta','w') as f:
    for tag, fcsv in [('abflow_1shot_seed2023','raw/abflow_1shot_seed2023__candidates.csv'),
                      ('abflow_g30_seed20261114','raw/abflow_g30_seed20261114__candidates.csv')]:
        for c in csv.DictReader(open(fcsv)):
            f.write(f">{tag}__{c['candidate_id']}_H|{tag}\n{c['heavy_sequence']}\n")
            f.write(f">{tag}__{c['candidate_id']}_L|{tag}\n{c['light_sequence']}\n")
            n+=2
print('fasta records:', n)

# metrics.csv from metrics_summary.json (population stats)
with open('metrics.csv','w',newline='') as f:
    w=csv.writer(f)
    w.writerow(['population','n','metric','mean','std','min','max','unit','source'])
    ms=json.load(open('raw/metrics_summary.json'))
    for pop, d in ms.items():
        n_=d.get('n','')
        for k,v in d.items():
            if isinstance(v,dict) and 'mean' in v:
                w.writerow([pop,n_,k,v['mean'],v.get('std',''),v.get('min',''),v.get('max',''),
                            'AAR: fraction; RMSD: angstrom; TMscore/LDDT/DockQ: score', f'raw/metrics_summary.json'])
print('metrics.csv written')
