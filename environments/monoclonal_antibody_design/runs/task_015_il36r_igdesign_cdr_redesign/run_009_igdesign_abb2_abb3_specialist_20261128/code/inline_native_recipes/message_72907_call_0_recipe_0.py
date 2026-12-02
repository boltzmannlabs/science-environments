import pandas as pd, json, hashlib
ROOT='/home/boltzmann10/new_agent_scienece_env/antibody_design/task_015_il36r_igdesign_cdr_redesign/run_001_subagent_20261128T051639Z'
PHASE=ROOT+'/alternatives_20261128T170632Z'
RAW=PHASE+'/results/il36r_results/raw'; PRIOR=ROOT+'/results/il36r_results/raw'
n=json.load(open(PHASE+'/src/inputs/native_cdrs.json'))
NAT_VH=n['vh_119']; NAT_VL=n['vl_108']
CDR={'hcdr1':(25,33),'hcdr2':(50,58),'hcdr3':(96,108)}
def embed(cdrs):
    vh=NAT_VH
    for k,(a,b) in CDR.items():
        if k in cdrs: vh=vh[:a]+cdrs[k]+vh[b:]
    return vh
# Minimal single-CDR substitution variants: from existing pools, select designs differing from native at exactly 1-2 positions in one CDR only.
rows=[]
for tag,scope in [('hcdr3','hcdr3'),('hcdr123','hcdr123')]:
    df=pd.read_csv(PRIOR+f'/{tag}_100.csv')
    for _,r in df.iterrows():
        cd={c:r[c] for c in CDR if c in df.columns}
        vh=embed(cd)
        diffs=[i for i,(a,b) in enumerate(zip(vh,NAT_VH)) if a!=b]
        # which CDR(s)
        cdrs_hit={k for k,(a,b) in CDR.items() if any(a<=i<b for i in diffs)}
        if len(diffs)<=2 and len(cdrs_hit)==1:
            rows.append({'member_id':f'C_cons_{scope}_{vh[96:108]}_{len(rows)}','route':'C_conservative',
              'selection':f'minimal {len(diffs)} substitutions confined to {list(cdrs_hit)[0]}; native-loop geometry preservation hypothesis',
              'vh':vh,'vl':NAT_VL,'n_mutations':len(diffs),'cdrs_hit':list(cdrs_hit),'new_generator_draws':0})
    if len(rows)>=12: break
# dedup and cap
seen=set(); out=[]
for r in rows:
    if r['vh'] in seen or r['vh']==NAT_VH: continue
    seen.add(r['vh']); out.append(r)
out=out[:8]
open(RAW+'/design_c_variants.csv','w').write(pd.DataFrame(out).to_csv(index=False))
print('DESIGN_C variants',len(out),'new draws 0')
for r in out[:6]: print(' ',r['member_id'][:40],r['n_mutations'],r['cdrs_hit'])
