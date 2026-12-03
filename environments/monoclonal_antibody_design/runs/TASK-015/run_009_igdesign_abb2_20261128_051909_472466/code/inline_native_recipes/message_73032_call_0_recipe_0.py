import json, pandas as pd, hashlib
ROOT='/home/boltzmann10/new_agent_scienece_env/antibody_design/task_015_il36r_igdesign_cdr_redesign/run_001_subagent_20261128T051639Z'
PHASE=ROOT+'/alternatives_20261128T170632Z'; OUT=PHASE+'/results/il36r_results'; RAW=OUT+'/raw'
def sha(p): return hashlib.sha256(open(p,'rb').read()).hexdigest()
rows=[]
pub={'ABB2':[0.6209,0.3009,0.6636,0.5699,0.3777],'ABB3':[0.6263,0.3967,1.1363,0.8428,0.5498],
 'ABB3-LM':[1.1884,0.7102,1.2133,1.0856,0.6509],'ESMFold':[1.0185,0.6513,3.3469,2.2844,1.1768]}
for pred,vals in pub.items():
    for reg,v in zip(['HCDR1','HCDR2','HCDR3','HCDR123','Fv'],vals):
        rows.append({'scope':'source_reported','predictor':pred,'member':'unmodified_reference','region':reg,'value_A':v,'status':'published_native_row','note':'released Spesolimab control; separate scope; not a candidate'})
for pred,f in [('ABB2','abb2_alt_scrmsd.json'),('ABB3','abb3_alt_scrmsd.json')]:
    d=json.load(open(RAW+'/'+f))
    for reg,v in d['native_control']['scrmsd_A'].items():
        rows.append({'scope':'computed','predictor':pred,'member':'native_reference','region':reg,'value_A':v,'status':'native_control_gate_PASS','note':'local matched 6U6U N/CA/C/O; native-first'})
    for mid,r in d['candidates'].items():
        if 'scrmsd_A' not in r: continue
        for reg,v in r['scrmsd_A'].items():
            rows.append({'scope':'computed','predictor':pred,'member':mid,'region':reg,'value_A':v,'status':'new_candidate','note':'predictor-specific; no averaging'})
for pred,v in [('ABB2',0.5210),('ABB2',0.4611)]:
    rows.append({'scope':'prior_computed','predictor':pred,'member':'prior_best_candidate' if v>0.5 else 'prior_native','region':'Fv','value_A':v,'status':'prior_baseline','note':'prior run valid negative; bytes preserved'})
for p in json.load(open(RAW+'/alt_panel.json')):
    rows.append({'scope':'unavailable','predictor':'Boltz2','member':p['member_id'],'region':'Fv','value_A':'','status':'external_queue_pending','note':'original accepted jobs; no resubmission; UNAVAILABLE not zero'})
pd.DataFrame(rows).to_csv(OUT+'/benchmark_comparison.csv',index=False)
print('comparison rows',len(rows),sha(OUT+'/benchmark_comparison.csv')[:12])
