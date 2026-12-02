import json, hashlib, pandas as pd
ROOT='/home/boltzmann10/new_agent_scienece_env/antibody_design/task_015_il36r_igdesign_cdr_redesign/run_001_subagent_20261128T051639Z'
OUT=ROOT+'/results/il36r_results'; RAW=OUT+'/raw'
def sha(p): return hashlib.sha256(open(p,'rb').read()).hexdigest()
rows=[]
# published reference rows (source-reported, separate scope)
pub={'ABB2':[0.6209,0.3009,0.6636,0.5699,0.3777],'ABB3':[0.6263,0.3967,1.1363,0.8428,0.5498],
     'ABB3-LM':[1.1884,0.7102,1.2133,1.0856,0.6509],'ESMFold':[1.0185,0.6513,3.3469,2.2844,1.1768]}
for pred,vals in pub.items():
    for region,v in zip(['HCDR1','HCDR2','HCDR3','HCDR123','Fv'],vals):
        rows.append({'scope':'source_reported','predictor':pred,'member':'unmodified_reference','region':region,
                     'value_A':v,'status':'published_native_control','note':'released Spesolimab native row; not a candidate score; not comparable across predictors'})
# executed ABB2 native control + candidates
abb2=json.load(open(RAW+'/abb2_scrmsd.json'))
for region,v in abb2['native_control']['scrmsd_A'].items():
    rows.append({'scope':'computed','predictor':'ABB2','member':'unmodified_reference','region':region,'value_A':v,
                 'status':'native_control_gate_PASS' if abb2['native_control']['gate_pass'] else 'native_control_gate_FAIL',
                 'note':'local rank-0 unrefined model, 6u6u VH119/VL108 N/CA/C/O Kabsch; within pre-frozen tolerance of published ABB2 row; NOT Boltz2'})
for mid,res in abb2['candidates'].items():
    if 'scrmsd_A' not in res: continue
    for region,v in res['scrmsd_A'].items():
        rows.append({'scope':'computed','predictor':'ABB2','member':mid,'region':region,'value_A':v,
                     'status':'candidate','note':'local predictor-specific independent-method; native VL + framework preserved'})
# AAR rows
for tag in ['hcdr3_1shot','hcdr3_100','hcdr123_1shot','hcdr123_100']:
    d=json.load(open(RAW+f'/{tag}_aar.json'))
    for cdr,v in d['per_cdr_aar'].items():
        if cdr.endswith('_all'): continue
        rows.append({'scope':'computed','predictor':'IgDesign','member':tag,'region':cdr,'value_A':v,
                     'status':'AAR_0_to_1_higher','note':f'AAR (not angstrom); budget={d["budget"]}, n={d["n_samples"]}; native in evaluator'})
# unavailable Boltz2
for p in json.load(open(RAW+'/boltz2_panel.json')):
    rows.append({'scope':'unavailable','predictor':'Boltz2','member':p['member_id'],'region':'Fv','value_A':'',
                 'status':'external_queue_pending','note':'13 jobs accepted/unknown >7h; no metrics; not resubmitted; UNAVAILABLE not zero'})
pd.DataFrame(rows).to_csv(OUT+'/benchmark_comparison.csv',index=False)
print('comparison rows',len(rows),'sha',sha(OUT+'/benchmark_comparison.csv')[:12])
