import json, hashlib, pandas as pd, csv, os
ROOT='/home/boltzmann10/new_agent_scienece_env/antibody_design/task_015_il36r_igdesign_cdr_redesign/run_001_subagent_20261128T051639Z'
OUT=ROOT+'/results/il36r_results'; RAW=OUT+'/raw'
def sha(p): return hashlib.sha256(open(p,'rb').read()).hexdigest()
panel=json.load(open(RAW+'/boltz2_panel.json'))
abb2=json.load(open(RAW+'/abb2_scrmsd.json'))
NAT_VH=panel[0]['vh']; NAT_VL=panel[0]['vl']
# 1) designed_sequences.fasta — all 13 members, VH + VL with domain boundaries
with open(OUT+'/designed_sequences.fasta','w') as f:
    for p in panel:
        f.write(f">{p['member_id']}|VH|119aa|scope={p.get('source_run') or 'reference'}\n")
        for i in range(0,len(p['vh']),60): f.write(p['vh'][i:i+60]+'\n')
        f.write(f">{p['member_id']}|VL|108aa|native\n")
        for i in range(0,len(p['vl']),60): f.write(p['vl'][i:i+60]+'\n')
# 2) shortlist.csv — ranked distinct candidates + control, changes from reference
rows=[]
for p in panel:
    vh=p['vh']; muts=[(i+1,a,b) for i,(a,b) in enumerate(zip(vh,NAT_VH)) if a!=b]
    sc=abb2['candidates'].get(p['member_id'],{}).get('scrmsd_A',abb2['native_control']['scrmsd_A'])
    rows.append({'member_id':p['member_id'],'source_run':p.get('source_run') or 'reference',
      'selection':p['selection'],'vh_mutations_vs_reference':len(muts),
      'mutation_positions_1based':';'.join(str(m[0]) for m in muts),
      'mutation_detail':';'.join(f'{m[0]}{m[1]}>{m[2]}' for m in muts),
      'vl_native':p['vl']==NAT_VL,'abb2_fv_scrmsd_A':sc.get('Fv',''),
      'abb2_hcdr3_scrmsd_A':sc.get('HCDR3',''),'status':'control' if p['member_id']=='reference' else 'candidate'})
rows_sorted=[r for r in rows if r['status']=='control']+sorted([r for r in rows if r['status']=='candidate'],key=lambda r:r['abb2_fv_scrmsd_A'])
pd.DataFrame(rows_sorted).to_csv(OUT+'/shortlist.csv',index=False)
print('fasta',sha(OUT+'/designed_sequences.fasta')[:12],'shortlist rows',len(rows_sorted))
