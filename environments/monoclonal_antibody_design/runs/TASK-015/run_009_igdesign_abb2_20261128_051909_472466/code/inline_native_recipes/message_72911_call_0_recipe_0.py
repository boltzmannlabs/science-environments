import json, pandas as pd, hashlib, os
ROOT='/home/boltzmann10/new_agent_scienece_env/antibody_design/task_015_il36r_igdesign_cdr_redesign/run_001_subagent_20261128T051639Z'
PHASE=ROOT+'/alternatives_20261128T170632Z'
RAW=PHASE+'/results/il36r_results/raw'
n=json.load(open(PHASE+'/src/inputs/native_cdrs.json')); NAT_VH=n['vh_119']; NAT_VL=n['vl_108']
A=json.load(open(RAW+'/design_a_selected.json'))
B=pd.read_csv(RAW+'/design_b_samples.csv')
C=pd.read_csv(RAW+'/design_c_variants.csv')
# rank B by CE (lower better), take 5 distinct
bcols=['hcdr1','hcdr2','hcdr3']
B['ce']=sum(B[f'ce_loss_independent_{c}'] for c in bcols)
B=B.drop_duplicates(subset=bcols).sort_values('ce').head(5)
panel=[{'member_id':'native_reference','route':'control','vh':NAT_VH,'vl':NAT_VL,'selection':'unmodified Spesolimab native; separate baseline, not eligible winner'}]
seen={NAT_VH}
def add(mid,route,vh,vl,sel,**kw):
    if vh in seen: return
    fw=vh[:25]+vh[33:50]+vh[58:96]+vh[108:]; natfw=NAT_VH[:25]+NAT_VH[33:50]+NAT_VH[58:96]+NAT_VH[108:]
    assert len(vh)==119 and vl==NAT_VL and fw==natfw, mid
    seen.add(vh); panel.append(dict(member_id=mid,route=route,vh=vh,vl=vl,selection=sel,**kw))
for p in A: add(p['member_id'],'A_reselect',p['vh'],p['vl'],p['selection'],origin=p['origin'])
for i,(_,r) in enumerate(B.iterrows()):
    cd={c:r[c] for c in bcols}; vh=NAT_VH
    for k,(a,b) in {'hcdr1':(25,33),'hcdr2':(50,58),'hcdr3':(96,108)}.items(): vh=vh[:a]+cd[k]+vh[b:]
    add(f'B_new_igdesign_{i+1}','B_new_design',vh,NAT_VL,f'new seed101 4x6x1 temp0.8 CE={r.ce:.4f}',new_generator_draws=24)
for _,r in C.iterrows(): add(r.member_id,'C_conservative',r.vh,r.vl,r.selection,new_generator_draws=0)
assert len(panel)-1<=24, len(panel)
open(RAW+'/alt_panel.json','w').write(json.dumps(panel,indent=2))
print('panel',len(panel),'(native +',len(panel)-1,'distinct candidates)')
from collections import Counter
print(Counter(p['route'] for p in panel))
