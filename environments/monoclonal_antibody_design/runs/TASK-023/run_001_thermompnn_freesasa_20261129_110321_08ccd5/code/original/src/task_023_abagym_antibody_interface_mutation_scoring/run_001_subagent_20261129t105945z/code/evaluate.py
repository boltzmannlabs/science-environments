#!/usr/bin/env python3
"""EVALUATOR-ONLY stage: join held-out labels AFTER score freeze and compute metrics.

This is the first and only stage that reads DMS_score / MinMax /
Rank_quartile_normalized columns, writing them to a dedicated evaluation table.
No score, sign, threshold or hyperparameter is chosen here: all come from the
frozen pre-registration and frozen_scores.json.
"""
import csv
import json
import os
import hashlib
import numpy as np
from scipy.stats import spearmanr, rankdata
from sklearn.metrics import roc_auc_score

ROOT = "/home/boltzmann10/new_agent_scienece_env/antibody_design/task_023_abagym_antibody_interface_mutation_scoring/run_001_subagent_20261129T105945Z"
SRC = os.path.join(ROOT, "src/task_023_abagym_antibody_interface_mutation_scoring/run_001_subagent_20261129T105945Z/inputs")
RAW = os.path.join(ROOT, "results/task_023_abagym_antibody_interface_mutation_scoring/run_001_subagent_20261129T105945Z/raw")
RES = os.path.join(ROOT, "results/task_023_abagym_antibody_interface_mutation_scoring/run_001_subagent_20261129T105945Z")
CSV = os.path.join(SRC, "AbAgym_data_full_interface.csv")
LABEL_COLS = ["DMS_score","MinMax_normalized_DMS_score","Rank_quartile_normalized_DMS_score"]
METHODS = {
    "WF1_thermompnn_stability": ("WF1_disruptive_ddg","higher = more disruptive"),
    "WF2_rsa_accessibility": ("WF2_disruptive_neg_rsa","higher = more disruptive"),
    "WF3_rank_aggregate": ("WF3_aggregate_disruptive","higher = more disruptive"),
}

def sha256(p):
    h=hashlib.sha256()
    with open(p,'rb') as f:
        for b in iter(lambda:f.read(65536),b''): h.update(b)
    return h.hexdigest()

def bootstrap_ci(x, y, kind, labels, n=2000, seed=20261129):
    rng=np.random.default_rng(seed)
    vals=[]
    m=len(x)
    for _ in range(n):
        idx=rng.integers(0,m,m)
        if len(set(labels[idx]))<2 or np.std(x[idx])==0 or np.std(y[idx])==0: continue
        if kind=='spearman':
            v=spearmanr(x[idx],y[idx]).statistic
        else:
            v=roc_auc_score(labels[idx],x[idx])
        if np.isfinite(v): vals.append(v)
    if not vals: return None,None,0
    return float(np.percentile(vals,2.5)),float(np.percentile(vals,97.5)),len(vals)

def main():
    frozen=json.load(open(os.path.join(RAW,'frozen_scores.json')))
    manifest=json.load(open(os.path.join(RAW,'frozen_scores.sha256.manifest.json')))
    assert sha256(os.path.join(RAW,'frozen_scores.json'))==manifest['frozen_scores_sha256'], 'score freeze hash changed'
    # Check all raw score hashes unchanged
    for key,p in [('WF1_sha256','WF1_thermompnn_scores.json'),('WF2_sha256','WF2_rsa_scores.json'),('WF3_sha256','WF3_rank_aggregate.json')]:
        assert sha256(os.path.join(RAW,p))==manifest[key], f'{key} changed after freeze'
    # Quarantine labels to a dedicated evaluation table (no labels in scoring files)
    labels={}
    with open(CSV,newline='') as fh:
        for r in csv.DictReader(fh):
            if r['DMS_name']=='EGFR_2013_Cetuximab' and r['chain'] in ('H','L'):
                labels[r['mut_name']]={c:float(r[c]) for c in LABEL_COLS}
    names=sorted(frozen['scores'])
    assert set(names)==set(labels), (len(names),len(labels))
    eval_path=os.path.join(RAW,'evaluation_labels_isolated.csv')
    with open(eval_path,'w',newline='') as fh:
        w=csv.writer(fh); w.writerow(['mut_name']+LABEL_COLS)
        for n in names: w.writerow([n]+[labels[n][c] for c in LABEL_COLS])
    # Metrics
    y=np.array([labels[n]['DMS_score'] for n in names])
    # pre-registered top5% disruptive = LOWEST DMS_score, threshold = 5th percentile,
    # ties by ascending mut_name to exactly ceil(0.05*659)=33
    k=int(np.ceil(0.05*len(names)))
    thresh=float(np.percentile(y,5,method='linear'))
    cand=sorted([n for n in names if labels[n]['DMS_score']<=thresh])
    if len(cand)>k: cand=cand[:k]
    if len(cand)<k:
        rest=sorted([n for n in names if n not in cand], key=lambda n:(labels[n]['DMS_score'],n))
        cand+=rest[:k-len(cand)]
    positives=set(cand)
    ylabel=np.array([1 if n in positives else 0 for n in names])
    tie_count=int(np.sum(np.isclose(y,thresh)))
    metrics=[]
    metrics.append({'metric':'population_summary','value':len(names),'definition':'frozen 659 unique antibody H/L interface mutations', 'population':'EGFR_2013_Cetuximab'})
    metrics.append({'metric':'top5_disruptive_threshold','value':thresh,'definition':'5th percentile of raw DMS_score (linear interpolation)','units':'DMS_score units (source assay)'})
    metrics.append({'metric':'top5_positive_count','value':int(ylabel.sum()),'definition':'ceil(0.05*659)=33 lowest DMS_score variants; ties broken by ascending mut_name','units':'count'})
    metrics.append({'metric':'top5_threshold_tie_count','value':tie_count,'definition':'number of variants with DMS_score exactly equal to the 5% threshold','units':'count'})
    for method,(field,direction) in METHODS.items():
        x=np.array([frozen['scores'][n][field] for n in names])
        rho=spearmanr(x,y)
        auc=roc_auc_score(ylabel,x)
        lo,hi,nb=bootstrap_ci(x,y,'spearman',ylabel)
        alo,ahi,na=bootstrap_ci(x,y,'auc',ylabel)
        metrics.append({'metric':'spearman_rho','method':method,'value':float(rho.statistic) if np.isfinite(rho.statistic) else None,
            'pvalue':float(rho.pvalue) if np.isfinite(rho.pvalue) else None,
            'definition':'Spearman rank correlation between frozen computational disruptive score and raw DMS_score','units':'rho','n_evaluated':len(names),
            'bootstrap_ci95':[lo,hi],'bootstrap_resamples_used':nb,'bootstrap_seed':20261129})
        metrics.append({'metric':'roc_auc_top5_disruptive','method':method,'value':float(auc),
            'definition':'ROC-AUC predicting top-5%-disruptive class from frozen computational disruptive score','units':'AUC','n_evaluated':len(names),
            'n_positive':int(ylabel.sum()),'n_negative':int((1-ylabel).sum()),
            'bootstrap_ci95':[alo,ahi],'bootstrap_resamples_used':na,'bootstrap_seed':20261129})
        metrics.append({'metric':'score_direction','method':method,'value':direction,'definition':'pre-registered in preregistration.json before label join'})
    # Top-20 predicted binding-retaining from FROZEN scores only (lowest disruptive WF1 ddG)
    order=sorted(names,key=lambda n:(frozen['scores'][n]['WF1_disruptive_ddg'],n))
    top20=[{'rank':i+1,'mut_name':n,'WF1_disruptive_ddg':frozen['scores'][n]['WF1_disruptive_ddg'],
            'WF1_rank_disruptive':frozen['scores'][n]['WF1_rank_disruptive'],
            'chain':frozen['scores'][n]['chain'],'pdb_resseq':frozen['scores'][n]['pdb_resseq'],
            'wildtype':frozen['scores'][n]['wildtype'],'mutation':frozen['scores'][n]['mutation']}
           for i,n in enumerate(order[:20])]
    out={'evaluated_at_utc':__import__('datetime').datetime.now(__import__('datetime').timezone.utc).isoformat(timespec='seconds'),
         'frozen_scores_sha256':sha256(os.path.join(RAW,'frozen_scores.json')),
         'evaluation_labels_sha256':sha256(eval_path),
         'source_csv_sha256':sha256(CSV),
         'label_isolation':'labels joined only after frozen score hash verified; labels stored in dedicated evaluation table',
         'metrics':metrics,'top20_binding_retaining':top20,
         'positive_mut_names':sorted(positives),
         'common_intersection_count':len(names)}
    p=os.path.join(RES,'metrics.json')
    json.dump(out,open(p,'w'),indent=2)
    print(json.dumps({'metrics':p,'sha256':sha256(p),'n_metrics':len(metrics),
                      'results':[(m.get('method'),m['metric'],m.get('value')) for m in metrics if m['metric'] in ('spearman_rho','roc_auc_top5_disruptive')]}))

if __name__=='__main__':
    main()
