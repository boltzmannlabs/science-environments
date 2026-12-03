#!/usr/bin/env python3
"""Phase alternatives numeric E2 per-CDR amino-acid recovery (AAR).

Pure postprocess calculator over PRESERVED generator outputs; no model rerun.
Native sequence and declared editable masks are read from src/inputs/native_cdrs.json.
Only editable CDR positions enter the denominator; framework/VL/native control excluded.
Scope labels are explicit: reused-panel descriptive (A), first-draw and best-of-24
within one NEW 24-draw pool (B, NOT an independently executed 1-shot/best-of-100),
known-parent optimization (C). Native 1 is NOT a designed winner.
"""
import json, math
from pathlib import Path
import pandas as pd

PHASE = Path(__file__).resolve().parent.parent.parent
RAW = PHASE/'results/il36r_results/raw'
nat = json.load(open(PHASE/'src/inputs/native_cdrs.json'))
NAT = {k:nat[k] for k in ('hcdr1','hcdr2','hcdr3')}
VH = nat['vh_119']
SLICE = {'hcdr1':(25,33),'hcdr2':(50,58),'hcdr3':(96,108)}  # 0-based half-open on VH119

def aar(design, region):
    """Design may be 'X' padded for length mismatch; native kept in evaluator."""
    native = NAT[region]
    n = max(len(design),len(native))
    g = str(design).ljust(n,'X'); r = native.ljust(n,'X')
    matches = sum(a==b for a,b in zip(g,r))
    return matches, n, matches/n

def cdrs_from_vh(vh):
    return {k:vh[a:b] for k,(a,b) in SLICE.items()}

def summarize(items, scope):
    """items: list of (label, cdr_dict)."""
    out = {'scope':scope,'n_samples':len(items),'per_cdr':{},'joint':{}}
    for reg in ('hcdr1','hcdr2','hcdr3'):
        recs=[aar(d[reg],reg) for _,d in items]
        out['per_cdr'][reg]={'first':{'matches':recs[0][0],'denominator':recs[0][1],'AAR':round(recs[0][2],4)},
                             'max':{'matches':max(r[0] for r in recs),'denominator':max(r[1] for r in recs),
                                    'AAR':round(max(r[2] for r in recs),4)},
                             'max_member':items[max(range(len(recs)),key=lambda i:recs[i][2])][0]}
    # joint length-weighted recovery over the SAME sequence (28 editable positions for HCDR123)
    joint=[]
    for label,d in items:
        m=sum(aar(d[r],r)[0] for r in ('hcdr1','hcdr2','hcdr3'))
        joint.append((m,28,m/28,label))
    out['joint']['first']={'matches':joint[0][0],'denominator':28,'AAR':round(joint[0][2],4)}
    best=max(joint)
    out['joint']['max']={'matches':best[0],'denominator':28,'AAR':round(best[2],4),'member':best[3]}
    return out

def main():
    result={'native_control':{'member':'native_reference','excluded_from_design_winners':True,
             'per_cdr':{r:{'matches':len(NAT[r]),'denominator':len(NAT[r]),'AAR':1.0} for r in NAT},
             'joint':{'matches':28,'denominator':28,'AAR':1.0}},
            'denominator_basis':'HCDR1 8 + HCDR2 8 + HCDR3 12 = 28 editable positions; framework/VL protected and excluded',
            'arms':{}}
    # A: reselected from preserved pools
    A=json.load(open(RAW/'design_a_selected.json'))
    items=[(p['member_id'],cdrs_from_vh(p['vh'])) for p in A]
    result['arms']['DESIGN_A']=summarize(items,'reused-pool descriptive recovery (NOT new generation; NOT independent 1-shot/best-of-100)')
    # B: 24 NEW draws, all HCDR3
    B=pd.read_csv(RAW/'design_b_samples.csv')
    items=[(f'B_draw{i+1}',{'hcdr1':NAT['hcdr1'],'hcdr2':NAT['hcdr2'],'hcdr3':r['hcdr3']}) for i,(_,r) in enumerate(B.iterrows())]
    result['arms']['DESIGN_B']=summarize(items,'one NEW 24-draw pool: first-draw and best-of-24 descriptive; NOT separately executed 1-shot/best-of-100')
    # C: known-parent optimization
    C=pd.read_csv(RAW/'design_c_variants.csv')
    items=[(r['member_id'],cdrs_from_vh(r['vh'])) for _,r in C.iterrows()]
    result['arms']['DESIGN_C']=summarize(items,'known-parent minimal-substitution optimization (biased by construction; not unbiased reconstruction)')
    p=PHASE/'results/il36r_results/raw/e2_aar_numeric.json'
    p.write_text(json.dumps(result,indent=2)+'\n')
    print('B HCDR3 first',result['arms']['DESIGN_B']['per_cdr']['hcdr3']['first'])
    print('B HCDR3 best ',result['arms']['DESIGN_B']['per_cdr']['hcdr3']['max'])
    print('A HCDR3 best ',result['arms']['DESIGN_A']['per_cdr']['hcdr3']['max'])
    print('A joint best ',result['arms']['DESIGN_A']['joint']['max'])
    print('wrote',p)

if __name__=='__main__': main()
