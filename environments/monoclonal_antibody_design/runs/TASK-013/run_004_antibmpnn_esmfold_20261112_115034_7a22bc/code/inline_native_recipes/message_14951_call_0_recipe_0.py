import csv, json
R='/home/boltzmann10/agent_scientist_boltpro_tols_scitenist_modify/science-environments/environments/antibody_design/results/task_013_c5_igdesign_cdr_redesign'
esm=json.load(open(f'{R}/evidence/raw/scrmsd_esmfold_results.json'))
with open(f'{R}/shortlist.csv') as f:
    rows=list(csv.DictReader(f))
fields=list(rows[0].keys())
for r in rows:
    cid=r['candidate_id']
    r['scrmsd_esmfold_Fv_CA_A']=('%.3f'%esm[cid]['scrmsd_ca_rmsd_A']) if cid in esm else ''
with open(f'{R}/shortlist.csv','w',newline='') as f:
    w=csv.DictWriter(f,fieldnames=fields); w.writeheader(); w.writerows(rows)
print('cols:',fields)
print(open(f'{R}/shortlist.csv').read().split('\n')[2][:250])
