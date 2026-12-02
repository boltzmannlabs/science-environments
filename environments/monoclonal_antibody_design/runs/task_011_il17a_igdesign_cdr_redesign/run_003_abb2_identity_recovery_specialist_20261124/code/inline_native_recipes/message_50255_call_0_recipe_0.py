import json, csv, os
TASK='/home/boltzmann10/new_agent_scienece_env/antibody_design/task_011_il17a_igdesign_cdr_redesign'
RAW=os.path.join(TASK,'results','raw')
met=json.load(open(os.path.join(RAW,'boltz2_metrics.json')))['results']
panel=json.load(open(os.path.join(RAW,'boltz2_panel.json')))
nat=met['native_reference']
# shortlist: ranked distinct candidates by Fv scRMSD; exclusion reasons for non-shortlisted
ranked=sorted([ (mid,m) for mid,m in met.items() if mid!='native_reference'], key=lambda kv: kv[1]['fv_scrmsd'])
rows=[]
for rank,(mid,m) in enumerate(ranked[:8],1):
    p=[x for x in panel['panel'] if x['id']==mid][0]
    rows.append({'rank':rank,'candidate_id':mid,'selection_basis':'lowest Fv scRMSD (Boltz2 vs experimental 6PPG Fv), all framework/VL constraints preserved',
                 'fv_scrmsd_A':m['fv_scrmsd'],'hcdr3_scrmsd_A':m['hcdr3_scrmsd'],'vh_plddt':m['vh_plddt'],
                 'exclusion_reason':''})
for rank,(mid,m) in enumerate(ranked[8:],9):
    rows.append({'rank':'','candidate_id':mid,'selection_basis':'',
                 'fv_scrmsd_A':m['fv_scrmsd'],'hcdr3_scrmsd_A':m['hcdr3_scrmsd'],'vh_plddt':m['vh_plddt'],
                 'exclusion_reason':f"below top-8 Fv scRMSD threshold ({m['fv_scrmsd']} A vs best {ranked[0][1]['fv_scrmsd']} A)"})
with open(os.path.join(TASK,'results','shortlist.csv'),'w',newline='') as f:
    w=csv.DictWriter(f,fieldnames=list(rows[0].keys())); w.writeheader(); w.writerows(rows)
for r in rows[:8]: print(r['rank'],r['candidate_id'],r['fv_scrmsd_A'])