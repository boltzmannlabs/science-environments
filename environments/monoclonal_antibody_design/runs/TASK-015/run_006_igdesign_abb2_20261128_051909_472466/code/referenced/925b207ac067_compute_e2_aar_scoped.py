#!/usr/bin/env python3
"""SCOPED numeric E2 amino-acid recovery — correction of compute_e2_aar.py scope bug.

Each member is scored ONLY over its actual declared frozen edit mask:
  HCDR3-only: positions 96..107 (0-based VH) -> 12 designed positions
  HCDR123:    25..32 + 50..57 + 96..107       -> 28 designed positions
Protected positions (framework, non-edited CDRs, whole VL) are EXCLUDED from
every AAR denominator. Full-CDR identity is retained ONLY as a clearly separate
descriptive field with protected flags — never as designed-scope recovery.

Scope labels:
  DESIGN_A: reused-panel descriptive; stratified H3-only vs H123, not pooled.
  DESIGN_B: one NEW 24-draw pool, HCDR3-only; first-of-24 and best-of-24,
            NOT an independently executed 1-shot or best-of-100.
  DESIGN_C: known-parent minimal-substitution optimization, declared H3-only.
Native control: all-CDR AAR 1.0 by definition, separate baseline, not a winner.
No model regeneration; pure postprocess over preserved outputs.
"""
import json
from pathlib import Path
import pandas as pd

PHASE = Path(__file__).resolve().parent.parent.parent
RAW_PRIOR = PHASE/'results/il36r_results/raw'
OUT = PHASE/'results/il36r_results_v3/raw'
nat = json.load(open(PHASE/'src/inputs/native_cdrs.json'))
NAT = {k:nat[k] for k in ('hcdr1','hcdr2','hcdr3')}
SLICE = {'hcdr1':(25,33),'hcdr2':(50,58),'hcdr3':(96,108)}
SCOPES = {'HCDR3':['hcdr3'], 'HCDR123':['hcdr1','hcdr2','hcdr3']}

def scope_of(member):
    origin = member.get('origin','')
    if 'hcdr123' in origin or 'hcdr123' in member.get('member_id',''): return 'HCDR123'
    if 'hcdr3' in origin or 'hcdr3' in member.get('member_id',''): return 'HCDR3'
    cdrs = member.get('cdrs') or {}
    if len(cdrs)>=3: return 'HCDR123'
    if 'hcdr123' in str(member.get('selection','')).lower(): return 'HCDR123'
    return 'HCDR3'

def cdrs_from_vh(vh):
    return {k:vh[a:b] for k,(a,b) in SLICE.items()}

def pos_match(design, region):
    native = NAT[region]; n = max(len(design),len(native))
    g = str(design).ljust(n,'X'); r = native.ljust(n,'X')
    return sum(a==b for a,b in zip(g,r)), n

def score_member(cdrs, scope):
    regs = SCOPES[scope]
    per = {}
    for reg in regs:
        m,n = pos_match(cdrs[reg],reg)
        per[reg] = {'matches':m,'denominator':n,'AAR':round(m/n,4)}
    joint_m = sum(per[r]['matches'] for r in regs)
    joint_n = sum(per[r]['denominator'] for r in regs)
    # separate descriptive full-CDR identity (includes protected CDRs) — NOT designed-scope AAR
    full_m = sum(pos_match(cdrs[r],r)[0] for r in ('hcdr1','hcdr2','hcdr3'))
    return {'declared_scope':scope,'designed_regions':regs,'per_designed_cdr':per,
            'designed_scope_joint':{'matches':joint_m,'denominator':joint_n,'AAR':round(joint_m/joint_n,4)},
            'full_cdr_identity_DESCRIPTIVE_ONLY':{'matches':full_m,'denominator':28,'AAR':round(full_m/28,4),
                'includes_protected_CDRs':True,'not_a_recovery_metric':True}}

def summarize(items):
    """items: list of dicts with 'label' and 'score' (scored member)."""
    out={}
    for scope in ('HCDR3','HCDR123'):
        sub=[x for x in items if x['score']['declared_scope']==scope]
        if not sub: continue
        joint=[x['score']['designed_scope_joint'] for x in sub]
        best=max(range(len(joint)),key=lambda i:joint[i]['AAR'])
        out[scope]={'n':len(sub),
          'first':{'matches':joint[0]['matches'],'denominator':joint[0]['denominator'],'AAR':joint[0]['AAR'],'member':sub[0]['label']},
          'best':{'matches':joint[best]['matches'],'denominator':joint[best]['denominator'],'AAR':joint[best]['AAR'],'member':sub[best]['label']}}
        for reg in SCOPES[scope]:
            recs=[x['score']['per_designed_cdr'][reg] for x in sub]
            k=max(range(len(recs)),key=lambda i:recs[i]['AAR'])
            out[scope][reg]={'best':recs[k],'member':sub[k]['label']}
    return out

def main():
    A=json.load(open(RAW_PRIOR/'design_a_selected.json'))
    B=pd.read_csv(RAW_PRIOR/'design_b_samples.csv')
    C=pd.read_csv(RAW_PRIOR/'design_c_variants.csv')
    result={'correction_of':'e2_aar_numeric.json','reason':'scope bug: protected HCDR1/HCDR2 were counted in HCDR3-only denominators',
      'denominators':{'HCDR3':12,'HCDR123':28},'protected_excluded':True,
      'native_control':{'AAR':1.0,'scope':'all-CDR reference by definition','not_a_designed_winner':True},
      'arms':{}}
    a_items=[{'label':p['member_id'],'score':score_member(cdrs_from_vh(p['vh']),scope_of(p))} for p in A]
    result['arms']['DESIGN_A']=dict(summarize(a_items),scope_label='reused-panel descriptive; stratified H3 vs H123, not pooled',
       members={x['label']:x['score'] for x in a_items})
    b_items=[]
    for i,(_,r) in enumerate(B.iterrows()):
        cdrs={'hcdr1':NAT['hcdr1'],'hcdr2':NAT['hcdr2'],'hcdr3':r['hcdr3']}
        b_items.append({'label':f'B_draw{i+1}','score':score_member(cdrs,'HCDR3')})
    result['arms']['DESIGN_B']=dict(summarize(b_items),scope_label='one NEW 24-draw HCDR3-only pool; first-of-24/best-of-24, NOT 1shot/best100',
       members={x['label']:x['score'] for x in b_items})
    c_items=[{'label':r['member_id'],'score':score_member(cdrs_from_vh(r['vh']),'HCDR3')} for _,r in C.iterrows()]
    result['arms']['DESIGN_C']=dict(summarize(c_items),scope_label='known-parent minimal-substitution optimization; declared HCDR3 mask',
       members={x['label']:x['score'] for x in c_items})
    OUT.mkdir(parents=True,exist_ok=True)
    p=OUT/'e2_aar_scoped_v2.json'; p.write_text(json.dumps(result,indent=2)+'\n')
    ex=a_items[0]['score']
    print('example',A[0]['member_id'],'scope',ex['declared_scope'],'joint',ex['designed_scope_joint'],
          'descriptive',ex['full_cdr_identity_DESCRIPTIVE_ONLY']['AAR'])
    print('A H3 best',result['arms']['DESIGN_A']['HCDR3']['best'])
    print('B H3 first',result['arms']['DESIGN_B']['HCDR3']['first'],'best',result['arms']['DESIGN_B']['HCDR3']['best'])
    print('wrote',p)

if __name__=='__main__': main()
