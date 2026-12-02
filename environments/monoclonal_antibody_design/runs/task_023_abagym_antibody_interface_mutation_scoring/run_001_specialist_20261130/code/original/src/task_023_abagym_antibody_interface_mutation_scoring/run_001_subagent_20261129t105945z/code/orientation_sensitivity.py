#!/usr/bin/env python3
"""Post-hoc orientation sensitivity analysis — NOT a new submitted metric.

The frozen pre-registration assumed LOW DMS_score = most disruptive. The
AbAgym source README (retrieved by the antigen researcher BEFORE the label
join) states that for this score family 'positive scores indicate escape
mutations' and '0 indicates no effect', implying HIGH DMS_score = more
disruptive. This script recomputes the identical pre-registered metric
definitions under that alternative label orientation, using the SAME frozen
scores and SAME deterministic threshold/tie rule. It is documented as a
post-hoc interpretation check only. It does not select a method, change any
frozen score, or override the primary pre-registered metrics.
"""
import csv
import json
import os
import numpy as np
from scipy.stats import spearmanr
from sklearn.metrics import roc_auc_score

ROOT = "/home/boltzmann10/new_agent_scienece_env/antibody_design/task_023_abagym_antibody_interface_mutation_scoring/run_001_subagent_20261129T105945Z"
RAW = os.path.join(ROOT, "results/task_023_abagym_antibody_interface_mutation_scoring/run_001_subagent_20261129T105945Z/raw")
RES = os.path.join(ROOT, "results/task_023_abagym_antibody_interface_mutation_scoring/run_001_subagent_20261129T105945Z")
frozen=json.load(open(os.path.join(RAW,'frozen_scores.json')))
primary=json.load(open(os.path.join(RES,'metrics.json')))
evalc=os.path.join(RAW,'evaluation_labels_isolated.csv')
rows=list(csv.DictReader(open(evalc)))
names=[r['mut_name'] for r in rows]
y=np.array([float(r['DMS_score']) for r in rows])
k=int(np.ceil(0.05*len(names)))
METHODS={'WF1_thermompnn_stability':'WF1_disruptive_ddg',
         'WF2_rsa_accessibility':'WF2_disruptive_neg_rsa',
         'WF3_rank_aggregate':'WF3_aggregate_disruptive'}
out={'status':'post_hoc_orientation_sensitivity_only',
     'not_used_for_method_selection':True,
     'source_justification':'AbAgym README: for signed DMS scores, 0=no effect, positive=escape mutations (disruptive binding); retrieved pre-join by antigen-researcher-v2',
     'frozen_scores_sha256':primary['frozen_scores_sha256'],
     'primary_orientation':'top5 disruptive = LOWEST DMS_score (frozen pre-registration)',
     'alternative_orientation':'top5 disruptive = HIGHEST DMS_score (source-implied)',
     'same_frozen_scores':True,
     'results':[]}
for method,field in METHODS.items():
    x=np.array([frozen['scores'][n][field] for n in names])
    # alternative positive class = top k HIGHEST DMS; deterministic tie by mut_name
    thresh=float(np.percentile(y,95,method='linear'))
    cand=sorted([n for n in names if float(dict((r['mut_name'],r['DMS_score']) for r in rows)[n])>=thresh])
    if len(cand)>k: cand=cand[:k]
    if len(cand)<k:
        rest=sorted([n for n in names if n not in cand],key=lambda n:(-float(dict((r['mut_name'],r['DMS_score']) for r in rows)[n]),n))
        cand+=rest[:k-len(cand)]
    lab=np.array([1 if n in set(cand) else 0 for n in names])
    auc=roc_auc_score(lab,x)
    rho=spearmanr(x,y).statistic
    out['results'].append({'method':method,'alternative_top5_threshold':thresh,
        'n_positive':int(lab.sum()),'n_negative':int((1-lab).sum()),
        'roc_auc_top5_disruptive_high_dms':float(auc),
        'spearman_rho_vs_raw_dms_unchanged':float(rho),
        'note':'rho numeric value identical to primary; only its scientific sign interpretation changes with DMS orientation'})
p=os.path.join(RES,'orientation_sensitivity.json')
json.dump(out,open(p,'w'),indent=2)
print(json.dumps({'out':p,'results':[(r['method'],round(r['roc_auc_top5_disruptive_high_dms'],4)) for r in out['results']]}))
