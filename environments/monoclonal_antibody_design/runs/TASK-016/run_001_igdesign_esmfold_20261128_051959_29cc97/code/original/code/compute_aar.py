"""Per-CDR AAR and CE scoring for Tezepelumab IgDesign reconstruction."""
import json
import pandas as pd
import numpy as np
from pathlib import Path

NATIVE = {'hcdr1':'GFTFRTYG','hcdr2':'IWYDGSNK','hcdr3':'ARAPQWELVHEAFDI'}

def aar(sample, native):
    if len(sample) != len(native): return 0.0
    return sum(a==b for a,b in zip(sample,native))/len(native)

def analyze_scope(path, scope):
    df = pd.read_csv(path)
    if 'sampled_seq' in df.columns:
        parts = df['sampled_seq'].str.split('|', expand=True)
        for i,cdr in enumerate(scope): df[cdr] = parts[i]
    # else: run_inference already split sampled_seq into region columns
    for cdr in scope:
        assert cdr in df.columns, f'missing CDR column {cdr} in {path}: {list(df.columns)}'
    for cdr in scope:
        df[f'{cdr}_aar'] = [aar(str(s), NATIVE[cdr]) for s in df[cdr]]
    loss_cols = [c for c in df.columns if c.startswith('ce_loss_independent_')]
    df[loss_cols] = df[loss_cols].apply(pd.to_numeric, errors='coerce')
    df['total_ce'] = df[loss_cols].sum(axis=1)
    df['total_aar'] = sum(df[f'{c}_aar'] for c in scope)/len(scope)
    top1 = df.sort_values('total_ce').iloc[0]
    best = df.sort_values('total_aar', ascending=False).iloc[0]
    out = {
      'scope': scope, 'n_samples': len(df),
      'native': {c:NATIVE[c] for c in scope},
      'evaluated_positions_zero_based': {'hcdr1':[25,32],'hcdr2':[50,57],'hcdr3':[96,110]},
      'sampling_count': len(df),
      'one_shot': {'definition':'lowest total independent CE sample',
        'sample_idx':int(top1.name),'total_ce':float(top1.total_ce),
        'per_cdr_aar':{c:float(top1[f'{c}_aar']) for c in scope},
        'mean_aar':float(top1.total_aar),
        'sequences':{c:str(top1[c]) for c in scope}},
      'best_of_100': {'definition':'max per-CDR AAR over executed samples',
        'per_cdr_max_aar':{c:float(df[f'{c}_aar'].max()) for c in scope},
        'max_mean_aar':float(df['total_aar'].max()),
        'best_sample_idx':int(best.name),
        'best_sample_per_cdr_aar':{c:float(best[f'{c}_aar']) for c in scope},
        'best_sample_mean_aar':float(best.total_aar)},
      'per_cdr_distribution': {c:{'mean':float(df[f'{c}_aar'].mean()),
        'std':float(df[f'{c}_aar'].std()),
        'exact_recovery_count':int((df[f'{c}_aar']==1.0).sum())} for c in scope},
    }
    df.to_csv(path.replace('.csv','_with_aar.csv'), index=False)
    return out
