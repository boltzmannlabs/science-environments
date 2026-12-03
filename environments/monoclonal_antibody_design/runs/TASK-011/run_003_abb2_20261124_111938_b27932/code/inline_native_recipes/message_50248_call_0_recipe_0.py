import json, csv, hashlib, os
TASK='/home/boltzmann10/new_agent_scienece_env/antibody_design/task_011_il17a_igdesign_cdr_redesign'
RAW=os.path.join(TASK,'results','raw')
panel=json.load(open(os.path.join(RAW,'boltz2_panel.json')))
met=json.load(open(os.path.join(RAW,'boltz2_metrics.json')))['results']
aar3=json.load(open(os.path.join(RAW,'igdesign_hcdr3_aar.json')))
aar123=json.load(open(os.path.join(RAW,'igdesign_hcdr3_aar.json')))

# candidates.csv
rows=[]
for p in panel['panel']:
    mid=p['id']; m=met[mid]
    vh,vl=p['vh'],p['vl']
    nat=panel['native_vh']
    diffs=sum(1 for a,b in zip(vh,nat) if a!=b)
    rows.append({'candidate_id':mid,'source':p['source'],'selection':p['selection'],
        'hcdr1':p['hcdr1'] or '','hcdr2':p['hcdr2'] or '','hcdr3':p['hcdr3'],
        'vh_mutations_vs_native':diffs,'vl':'native' if vl==panel['native_vl'] else 'MODIFIED',
        'vh_sha256':hashlib.sha256(vh.encode()).hexdigest()[:16],
        'fv_scrmsd':m['fv_scrmsd'],'hcdr3_scrmsd':m['hcdr3_scrmsd'],'vh_plddt':m['vh_plddt']})
with open(os.path.join(TASK,'results','candidates.csv'),'w',newline='') as f:
    w=csv.DictWriter(f,fieldnames=list(rows[0].keys())); w.writeheader(); w.writerows(rows)
print('candidates.csv:',len(rows))

# sequences.fasta
with open(os.path.join(TASK,'results','sequences.fasta'),'w') as f:
    for p in panel['panel']:
        f.write(f">{p['id']}|VH|{p['source']}\n{p['vh']}\n")
        f.write(f">{p['id']}|VL|native Afasevikumab kappa\n{p['vl']}\n")
print('sequences.fasta written')

# metrics.csv
mrows=[]
for p in panel['panel']:
    m=met[p['id']]
    mrows.append({'candidate_id':p['id'],
      'hcdr1_scrmsd_A':m['hcdr1_scrmsd'],'hcdr2_scrmsd_A':m['hcdr2_scrmsd'],
      'hcdr3_scrmsd_A':m['hcdr3_scrmsd'],'hcdr123_scrmsd_A':m['hcdr123_scrmsd'],
      'fv_scrmsd_A':m['fv_scrmsd'],'vh_plddt':m['vh_plddt'],'vl_plddt':m['vl_plddt']})
with open(os.path.join(TASK,'results','metrics.csv'),'w',newline='') as f:
    w=csv.DictWriter(f,fieldnames=list(mrows[0].keys())); w.writeheader(); w.writerows(mrows)
print('metrics.csv:',len(mrows))
print(open(os.path.join(TASK,'results','metrics.csv')).read()[:300])