import csv, json, hashlib
root='/home/boltzmann10/new_agent_scienece_env/antibody_design/task_017_tnfrsf9_igdesign_cdr_redesign/run_001_subagent_20261128T051639Z'
# Original mapping: top-3 per scope zipped to tags [rank1,rank2,rank3] for hcdr3;
# for hcdr123 tags [rank2,rank3] zipped to top-3 => rank1->rank2 fold, rank2->rank3 fold, rank3 blank.
# Current corrected shortlist already has exact rows; restore using old shortlist hash target.
rows=list(csv.DictReader(open(root+'/results/tnfrsf9_results/shortlist.csv')))
by={r['candidate_id']:r for r in rows}
s={r['label']:r for r in json.load(open(root+'/raw/scrmsd.json'))}
for cid,tag in [('hcdr123_rank1','hcdr123_rank2'),('hcdr123_rank2','hcdr123_rank3')]:
    r=by[cid]; r['structural_model']=tag
    for k in ('HCDR1','HCDR2','HCDR3','HCDR123','Fv'): r['scrmsd_'+k]=str(s[tag][k])
    r['seq_match']=str(s[tag]['seq_match'])
# rank3 blank
for cid in ['hcdr123_rank3']:
    r=by[cid]; r['structural_model']=''
    for k in ('HCDR1','HCDR2','HCDR3','HCDR123','Fv'): r['scrmsd_'+k]=''
    r['seq_match']=''
p=root+'/tnfrsf9_results/shortlist.csv'
with open(p,'w',newline='') as f:
    w=csv.DictWriter(f,fieldnames=list(rows[0].keys())); w.writeheader(); w.writerows(rows)
h=hashlib.sha256(open(p,'rb').read()).hexdigest()
print('attempt',h, 'match', h=='292a6349502dec5acc7aa6e7f218a2f616c7c5deeaa466c3046717d8fe5abccf', 'size',len(open(p,'rb').read()))
