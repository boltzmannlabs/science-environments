import pandas as pd, json, hashlib, os
ROOT='/home/boltzmann10/new_agent_scienece_env/antibody_design/task_015_il36r_igdesign_cdr_redesign/run_001_subagent_20261128T051639Z'
PHASE=ROOT+'/alternatives_20261128T170632Z'
PRIOR=ROOT+'/results/il36r_results/raw'
RAW=PHASE+'/results/il36r_results/raw'
def sha(p): return hashlib.sha256(open(p,'rb').read()).hexdigest()
NAT_VH=json.load(open(PHASE+'/src/inputs/native_cdrs.json'))['vh_119']; NAT_VL=json.load(open(PHASE+'/src/inputs/native_cdrs.json'))['vl_108']
CDR={'hcdr1':(25,33),'hcdr2':(50,58),'hcdr3':(96,108)}
def embed(cdrs):
    vh=NAT_VH
    for k,(a,b) in CDR.items():
        if k in cdrs:
            assert len(cdrs[k])==b-a,(k,cdrs[k]); vh=vh[:a]+cdrs[k]+vh[b:]
    return vh
sel=[]
# IgDesign pools: CE lower better. take low-CE distinct, then add diversity by max per-CDR difference
for tag,scope in [('hcdr3','HCDR3'),('hcdr123','HCDR123')]:
    df=pd.read_csv(PRIOR+f'/{tag}_100.csv')
    cols=[c for c in ['hcdr1','hcdr2','hcdr3'] if c in df.columns]
    ce=[f'ce_loss_independent_{c}' for c in cols]
    df['score']=df[ce].sum(axis=1)
    df=df.drop_duplicates(subset=cols).sort_values('score')
    for i,row in df.head(4).iterrows():
        cd={c:row[c] for c in cols}
        sel.append({'member_id':f'A_igdesign_{tag}_sel{i+1}','route':'A_reselect','origin':f'{tag}_100.csv',
          'selection':f'{scope} CE ascending rank {i+1} (score={row.score:.4f})','vh':embed(cd),'vl':NAT_VL,'cdrs':cd,'new_draws':0})
# AntiBMPNN pools: score is NLL, lower better. Take LOWEST score distinct, not highest.
for tag in ['hcdr3','hcdr123']:
    df=pd.read_csv(PRIOR+f'/antibmpnn_{tag}_results.csv')
    df=df.drop_duplicates(subset=['heavy_chain']).sort_values('score')  # corrected direction
    for i,(_,row) in enumerate(df.head(4).iterrows()):
        sel.append({'member_id':f'A_antibmpnn_{tag}_sel{i+1}','route':'A_reselect','origin':f'antibmpnn_{tag}_results.csv',
          'selection':f'{tag} NLL ascending rank {i+1} (score={row.score:.4f}; prior panel used descending)',
          'vh':row.heavy_chain,'vl':row.light_chain,'new_draws':0})
# enforce protection and dedup, ceiling 24
seen=set(); out=[]
for p in sel:
    fw=p['vh'][:25]+p['vh'][33:50]+p['vh'][58:96]+p['vh'][108:]
    nat_fw=NAT_VH[:25]+NAT_VH[33:50]+NAT_VH[58:96]+NAT_VH[108:]
    assert fw==nat_fw and p['vl']==NAT_VL and len(p['vh'])==119
    if p['vh'] in seen or p['vh']==NAT_VH: continue
    seen.add(p['vh']); out.append(p)
assert len(out)<=24
open(RAW+'/design_a_selected.json','w').write(json.dumps(out,indent=2))
print('DESIGN_A selected',len(out),'zero new draws')
for p in out: print(' ',p['member_id'],p['selection'][:60])
