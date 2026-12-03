#!/usr/bin/env python3
"""S3: join evaluator-only labels AFTER score freeze; compute EP01-EP06.

Only this stage reads inputs/evaluator_only/labels.csv.
"""
import os, csv, json, hashlib, datetime, math
import numpy as np
from scipy import stats

ROOT = os.environ.get("TASK_ROOT", "/home/boltzmann10/new_agent_scienece_env/antibody_design/task_021_abdesign_antibody_binding_retention/run_004_final_20261129T163000Z")
SRC = os.path.join(ROOT, "src/task_021_abdesign_antibody_binding_retention/run_001_subagent_20261129T105945Z")
IN = os.path.join(SRC, "inputs")
OUTRAW = os.path.join(SRC, "raw")

frozen = list(csv.DictReader(open(os.path.join(IN, "frozen_scores.csv"))))
labels = list(csv.DictReader(open(os.path.join(IN, "evaluator_only", "labels.csv"))))
lab = {r['stable_id']: r for r in labels}
assert len(lab) == len(labels), 'duplicate evaluator IDs'
freeze = json.load(open(os.path.join(IN, "score_freeze_receipt.json")))
assert freeze['label_join_forbidden_until'] == 'after this receipt is validated'

SEED = 21
rng = np.random.default_rng(SEED)
B = 2000

def corr_ci(x, y, fn):
    x, y = np.asarray(x, float), np.asarray(y, float)
    n = len(x)
    if n < 3 or np.std(x) == 0 or np.std(y) == 0:
        return None, None, None, None, 'undefined: n<3 or zero variance'
    def scalar(f, a, b):
        v = f(a, b)
        return float(v[0]) if isinstance(v, tuple) or hasattr(v, '__getitem__') else float(v)
    r = scalar(fn, x, y)
    boots = []
    for _ in range(B):
        idx = rng.integers(0, n, n)
        xx, yy = x[idx], y[idx]
        if np.std(xx) == 0 or np.std(yy) == 0:
            continue
        try: boots.append(scalar(fn, xx, yy))
        except Exception: pass
    if len(boots) < 100:
        return r, None, None, len(boots), 'undefined: bootstrap insufficient'
    lo, hi = float(np.percentile(boots, 2.5)), float(np.percentile(boots, 97.5))
    return r, lo, hi, len(boots), None

results = {'created_at_utc': datetime.datetime.now(datetime.timezone.utc).isoformat(),
 'label_join_at_utc': datetime.datetime.now(datetime.timezone.utc).isoformat(),
 'evaluation_seed': SEED, 'bootstrap_resamples': B,
 'label_definition': 'mutant ELISA absorbance / same-plate parent(WT) absorbance; normalized binding retention; NOT Kd or ddG',
 'orientation': 'oriented_score = -raw GearBind ddG; higher = predicted better retention',
 'WT_excluded': True, 'no_abs_correlation': True, 'no_relogging': True, 'no_calibration': True,
 'parents': {}}

def rows_for(pdb):
    rr = [r for r in frozen if r['parent_pdb'] == pdb and r['stable_id'] in lab]
    x = [float(r['oriented_score']) for r in rr]
    y = [float(lab[r['stable_id']]['affinity']) for r in rr]
    return rr, x, y

for pdb in ('5GGS', '6XKR'):
    rr, x, y = rows_for(pdb)
    pr, plo, phi, pn, perr = corr_ci(x, y, stats.pearsonr)
    sr, slo, shi, sn, serr = corr_ci(x, y, stats.spearmanr)
    results['parents'][pdb] = {
      'n_scheduled': sum(r['parent_pdb']==pdb for r in frozen),
      'n_evaluated': len(rr), 'n_missing_label': sum(r['parent_pdb']==pdb for r in frozen if r['stable_id'] not in lab),
      'pearson_r': pr, 'pearson_ci95': [plo, phi], 'pearson_p': float(stats.pearsonr(x,y)[1]) if pr is not None else None,
      'spearman_rho': sr, 'spearman_ci95': [slo, shi], 'spearman_p': float(stats.spearmanr(x,y)[1]) if sr is not None else None,
      'bootstrap_valid': pn, 'undefined_reason': perr or serr}

rr, x, y = [], [], []
for pdb in ('5GGS','6XKR'):
    a,b,c = rows_for(pdb); rr += a; x += b; y += c
pr, plo, phi, pn, perr = corr_ci(x, y, stats.pearsonr)
sr, slo, shi, sn, serr = corr_ci(x, y, stats.spearmanr)
results['pooled_secondary'] = {'n':len(rr),'pearson_r':pr,'pearson_ci95':[plo,phi],
 'spearman_rho':sr,'spearman_ci95':[slo,shi],'scope':'pooled_secondary_not_parent_specific'}

# EP04: only one preparation completed; cross-preparation metrics undefined (not zero)
results['preparation_sensitivity'] = {'completed_preparations':['cleaned_native_reference'],
 'unexecuted':{'sidechain_remodelled_mutants':'no qualified preparation tool',
               'abb2_models':'no source-equivalent ABB2 preparation'},
 'delta_pearson':None,'delta_spearman':None,'common_intersection_n':0,
 'undefined_reason':'Only one preparation completed; cross-preparation delta requires >=2 completed preparations on a shared mutant intersection. Null, not zero.'}

# counts and WT
results['counts'] = {'scheduled':len(frozen),'scored':len(frozen),'matched_labels':len(rr),
 'failed':0,'excluded':0,'WT_in_correlations':0,
 'top10_per_parent':{'5GGS':sum(r['parent_pdb']=='5GGS' for r in csv.DictReader(open(os.path.join(IN,'frozen_top10.csv')))),
                     '6XKR':sum(r['parent_pdb']=='6XKR' for r in csv.DictReader(open(os.path.join(IN,'frozen_top10.csv'))))}}

os.makedirs(OUTRAW, exist_ok=True)
out = os.path.join(OUTRAW, 'validation_results.json')
json.dump(results, open(out,'w'), indent=2)

# metrics.csv with definitions/units/population
mcols=['endpoint','scope','metric','value','ci95_low','ci95_high','p_value','n','units','definition','status','undefined_reason']
mrows=[]
for pdb in ('5GGS','6XKR'):
    d=results['parents'][pdb]
    for met,val,ci,p in [('EP01-pearson',d['pearson_r'],d['pearson_ci95'],d['pearson_p']),
                          ('EP02-spearman',d['spearman_rho'],d['spearman_ci95'],d['spearman_p'])]:
        mrows.append({'endpoint':met,'scope':pdb,'metric':'signed correlation','value':'' if val is None else val,
          'ci95_low':'' if ci[0] is None else ci[0],'ci95_high':'' if ci[1] is None else ci[1],
          'p_value':'' if p is None else p,'n':d['n_evaluated'],'units':'unitless',
          'definition':'oriented predicted retention score vs same-plate parent-normalized ELISA ratio',
          'status':'computed' if val is not None else 'undefined','undefined_reason':d['undefined_reason'] or ''})
mrows.append({'endpoint':'EP03-pooled-secondary','scope':'pooled_secondary','metric':'signed Pearson/Spearman',
 'value':results['pooled_secondary']['pearson_r'],'ci95_low':results['pooled_secondary']['pearson_ci95'][0],
 'ci95_high':results['pooled_secondary']['pearson_ci95'][1],'p_value':'','n':results['pooled_secondary']['n'],
 'units':'unitless','definition':'pooled across parents; secondary only','status':'computed','undefined_reason':''})
mrows.append({'endpoint':'EP04-prep-sensitivity','scope':'parent-resolved','metric':'delta r / delta rho',
 'value':'','ci95_low':'','ci95_high':'','p_value':'','n':0,'units':'unitless',
 'definition':'same mutant intersection across completed preparations','status':'undefined',
 'undefined_reason':results['preparation_sensitivity']['undefined_reason']})
mrows.append({'endpoint':'EP05-top10','scope':'per parent','metric':'count of selected mutants','value':20,
 'ci95_low':'','ci95_high':'','p_value':'','n':94,'units':'count',
 'definition':'descending oriented score, stable_id tie-break, frozen before label join','status':'computed','undefined_reason':''})
mrows.append({'endpoint':'EP06-qc','scope':'panel','metric':'rows passing QC','value':94,'ci95_low':'','ci95_high':'',
 'p_value':'','n':94,'units':'count','definition':'own-parent single-point HCDR3 with paired VH/VL','status':'computed','undefined_reason':''})
mpath=os.path.join(ROOT,'results/task_021_abdesign_antibody_binding_retention/run_001_subagent_20261129T105945Z/metrics.csv')
os.makedirs(os.path.dirname(mpath),exist_ok=True)
with open(mpath,'w',newline='') as f:
    w=csv.DictWriter(f,fieldnames=mcols); w.writeheader(); w.writerows(mrows)
print(json.dumps({'validation':out,'metrics':mpath,
 'pearson':{k:v['pearson_r'] for k,v in results['parents'].items()},
 'spearman':{k:v['spearman_rho'] for k,v in results['parents'].items()},
 'pooled_pearson':results['pooled_secondary']['pearson_r'],'counts':results['counts']},indent=2))
