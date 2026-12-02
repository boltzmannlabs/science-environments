import json, hashlib, pandas as pd, os
ROOT='/home/boltzmann10/new_agent_scienece_env/antibody_design/task_015_il36r_igdesign_cdr_redesign/run_001_subagent_20261128T051639Z'
PHASE=ROOT+'/alternatives_20261128T170632Z'; OUT=PHASE+'/results/il36r_results'; RAW=OUT+'/raw'
def sha(p): return hashlib.sha256(open(p,'rb').read()).hexdigest()
panel=json.load(open(RAW+'/alt_panel.json'))
a2=json.load(open(RAW+'/abb2_alt_scrmsd.json')); a3=json.load(open(RAW+'/abb3_alt_scrmsd.json'))
n=json.load(open(PHASE+'/src/inputs/native_cdrs.json'))
# 1) FASTA
with open(OUT+'/designed_sequences.fasta','w') as f:
    for p in panel:
        f.write(f">{p['member_id']}|VH|119aa|route={p['route']}\n")
        for i in range(0,119,60): f.write(p['vh'][i:i+60]+'\n')
        f.write(f">{p['member_id']}|VL|108aa|native\n")
        for i in range(0,108,60): f.write(p['vl'][i:i+60]+'\n')
# 2) shortlist: separate predictor columns, old/new/native comparison
prior=json.load(open(ROOT+'/results/il36r_results/raw/boltz2_panel.json'))
prior_res=json.load(open(ROOT+'/results/il36r_results/raw/abb2_scrmsd.json'))
nat2=a2['native_control']['scrmsd_A']; nat3=a3['native_control']['scrmsd_A']
rows=[]
for p in panel:
    mid=p['member_id']; vh=p['vh']
    muts=[i+1 for i,(a,b) in enumerate(zip(vh,n['vh_119'])) if a!=b]
    s2=(a2['native_control'] if mid=='native_reference' else a2['candidates'].get(mid,{})).get('scrmsd_A',{})
    s3=(a3['native_control'] if mid=='native_reference' else a3['candidates'].get(mid,{})).get('scrmsd_A',{})
    rows.append({'member_id':mid,'route':p['route'],'selection':p['selection'],'vh_mutations':len(muts),
      'mutation_positions_1based':';'.join(map(str,muts)),'vl_native':p['vl']==n['vl_108'],
      'abb2_fv_A':s2.get('Fv',''),'abb2_hcdr3_A':s2.get('HCDR3',''),
      'abb3_fv_A':s3.get('Fv',''),'abb3_hcdr3_A':s3.get('HCDR3',''),
      'status':'native_control' if mid=='native_reference' else 'new_candidate',
      'prior_best_fv_A':0.5210 if mid!='native_reference' else 0.4611})
pd.DataFrame(rows).to_csv(OUT+'/shortlist.csv',index=False)
print('FASTA+shortlist written',sha(OUT+'/designed_sequences.fasta')[:12],len(rows))
