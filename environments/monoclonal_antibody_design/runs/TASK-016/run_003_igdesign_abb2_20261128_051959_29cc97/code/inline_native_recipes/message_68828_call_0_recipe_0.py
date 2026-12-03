import json,hashlib
R='/home/boltzmann10/new_agent_scienece_env/antibody_design/task_016_tslp_igdesign_cdr_redesign/run_001_subagent_20261128T051639Z'
eps={e['id']:e for e in json.load(open(R+'/inputs/execution_records/plan.json'))['endpoints']}
def art(p): return {'path':f'{R}/{p}','sha256':hashlib.sha256(open(f'{R}/{p}','rb').read()).hexdigest()}
def endpoint(eid,path,val): return {'id':eid,'status':'computed','definition':eps[eid]['definition'],'control_id':eps[eid]['control_id'],'value':val,'evidence_path':path}
# S4
outs=['tslp_results/metrics_r2.json','tslp_results/benchmark_comparison_r2.csv','tslp_results/shortlist_r2.csv','tslp_results/report_r2.md','raw/scrmsd_all_r2.json']
ev={'outcome':'success','summary':'scRMSD over 44 structures with zero errors; native control reproduced published ordering; ranked shortlist and benchmark comparison assembled from validated measurements.',
 'artifacts':[art(p) for p in outs],
 'endpoints':[endpoint('scrmsd','raw/scrmsd_all_r2.json',0.766),endpoint('shortlist','tslp_results/shortlist_r2.csv',10),endpoint('benchcmp','tslp_results/benchmark_comparison_r2.csv',22)]}
open(R+'/inputs/execution_records/evidence_S4_r2.json','w').write(json.dumps(ev,indent=2))
# S5
outs5=['raw/wfb_self_reference_metrics_r2.json','tslp_results/wfb_comparison_r2.csv']
ev5={'outcome':'success','summary':'WF-B predictor-self-reference scRMSD computed for all four predictors; explicitly labelled non-comparable to released crystal values.',
 'artifacts':[art(p) for p in outs5],
 'endpoints':[endpoint('scrmsd','raw/wfb_self_reference_metrics_r2.json',4)]}
open(R+'/inputs/execution_records/evidence_S5_r2.json','w').write(json.dumps(ev5,indent=2))
