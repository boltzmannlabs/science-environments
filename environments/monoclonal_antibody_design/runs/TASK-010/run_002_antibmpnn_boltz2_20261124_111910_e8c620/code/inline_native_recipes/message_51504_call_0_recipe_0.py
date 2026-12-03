import json, copy
R='/home/boltzmann10/new_agent_scienece_env/antibody_design/task_010_chimera_epitope_conditioned_cdr_design'
plan=json.load(open(R+'/.execution/plan_v1.json'))
w=[s for s in plan['stages'] if s['id']=='W1_S3_evaluation'][0]
new=copy.deepcopy(w)
new['id']='W1_S3_evaluation_v2'
new['kind']='manual'
roles=[o['role'] for o in w['outputs']]
paths=['runs_w1_v2/evaluation_metrics.json','runs_w1_v2/evaluation_per_complex.csv']
new['outputs']=[{"path":p,"role":r} for p,r in zip(paths,roles)]
new.setdefault('parameters',{})['execution_note']='v2 manual record: evaluated by MAIN via official pinned baselines harness (chimera_utils.evaluate_prediction_full), identical definitions as P4 control'
json.dump(new, open(R+'/.execution/w1s3_replacement.json','w'), indent=2)
print('roles:', roles)