#!/usr/bin/env python3
"""Build WF3 pre-registered equal-weight rank aggregate and FREEZE all scores.

Label-free. Reads only the three raw score JSONs; writes:
- WF3_rank_aggregate.json
- frozen_scores.json (all methods, per-variant scores and derived ranks)
- frozen_scores.sha256.manifest.json
This is the one-way barrier: no experimental label column is read here.
"""
import json
import os
import hashlib
from datetime import datetime, timezone
from scipy.stats import rankdata

ROOT = "/home/boltzmann10/new_agent_scienece_env/antibody_design/task_023_abagym_antibody_interface_mutation_scoring/run_001_subagent_20261129T105945Z"
IN = os.path.join(ROOT, "src/task_023_abagym_antibody_interface_mutation_scoring/run_001_subagent_20261129T105945Z/inputs")
RAW = os.path.join(ROOT, "results/task_023_abagym_antibody_interface_mutation_scoring/run_001_subagent_20261129T105945Z/raw")

def sha256(p):
    h=hashlib.sha256()
    with open(p,'rb') as f:
        for b in iter(lambda:f.read(65536),b''): h.update(b)
    return h.hexdigest()

def main():
    wf1=json.load(open(os.path.join(RAW,'WF1_thermompnn_scores.json')))
    wf2=json.load(open(os.path.join(RAW,'WF2_rsa_scores.json')))
    s1={k:v['predicted_ddg_kcal_per_mol'] for k,v in wf1['scores'].items()}
    s2={k:v['predicted_disruptive_score'] for k,v in wf2['scores'].items()}
    names=sorted(set(s1)&set(s2))
    assert len(names)==659, len(names)
    # higher disruptive score = more disruptive for both methods
    r1=rankdata([s1[n] for n in names], method='average')
    r2=rankdata([s2[n] for n in names], method='average')
    agg={n:float(0.5*(a+b)/len(names)) for n,a,b in zip(names,r1,r2)}
    wf3={'workflow_id':'WF3_rank_aggregate',
         'method':'mean of within-method average percentile ranks of WF1 disruptive ddG and WF2 disruptive score (-RSA)',
         'weights':{'WF1':0.5,'WF2':0.5},
         'tie_rule':'average rank within method; deterministic order by mut_name',
         'generated_at_utc':datetime.now(timezone.utc).isoformat(timespec='seconds'),
         'scores':{n:{'mut_name':n,'aggregate_disruptive_score':v} for n,v in agg.items()}}
    p3=os.path.join(RAW,'WF3_rank_aggregate.json')
    json.dump(wf3,open(p3,'w'),indent=2)
    # Frozen bundle: no labels, one row per variant
    panel=json.load(open(os.path.join(IN,'scoring_panel.json')))
    nmap=json.load(open(os.path.join(IN,'numbering_map_anarci.json')))
    frozen={'frozen_at_utc':datetime.now(timezone.utc).isoformat(timespec='seconds'),
            'label_isolation':'No experimental label column was read when producing these scores or ranks.',
            'panel_sha256':sha256(os.path.join(IN,'scoring_panel.json')),
            'numbering_map_sha256':sha256(os.path.join(IN,'numbering_map_anarci.json')),
            'source_raw_score_hashes':{
                'WF1':sha256(os.path.join(RAW,'WF1_thermompnn_scores.json')),
                'WF2':sha256(os.path.join(RAW,'WF2_rsa_scores.json')),
                'WF3':sha256(p3)},
            'n_variants':len(names),'methods':['WF1_thermompnn_stability','WF2_rsa_accessibility','WF3_rank_aggregate'],
            'scores':{}}
    rank1={n:float(r) for n,r in zip(names,r1)}
    rank2={n:float(r) for n,r in zip(names,r2)}
    rank3=rankdata([agg[n] for n in names],method='average')
    for r in panel['panel']:
        n=r['mut_name']; m=nmap['per_mutant'][n]
        frozen['scores'][n]={
            'mut_name':n,'chain':r['chain'],'pdb_resseq':m['pdb_resseq'],
            'wildtype':r['wildtype'],'mutation':r['mutation'],
            'WF1_disruptive_ddg':float(s1[n]),'WF1_rank_disruptive':rank1[n],
            'WF2_disruptive_neg_rsa':float(s2[n]),'WF2_rank_disruptive':rank2[n],
            'WF3_aggregate_disruptive':float(agg[n]),'WF3_rank_disruptive':float(rank3[names.index(n)]),
        }
    fp=os.path.join(RAW,'frozen_scores.json')
    json.dump(frozen,open(fp,'w'),indent=2)
    manifest={'frozen_scores':fp,'frozen_scores_sha256':sha256(fp),
              'WF1_sha256':sha256(os.path.join(RAW,'WF1_thermompnn_scores.json')),
              'WF2_sha256':sha256(os.path.join(RAW,'WF2_rsa_scores.json')),
              'WF3_sha256':sha256(p3),
              'frozen_at_utc':frozen['frozen_at_utc'],
              'n_variants':len(names),
              'expected_population':659}
    mp=os.path.join(RAW,'frozen_scores.sha256.manifest.json')
    json.dump(manifest,open(mp,'w'),indent=2)
    print(json.dumps(manifest))

if __name__=='__main__':
    main()
