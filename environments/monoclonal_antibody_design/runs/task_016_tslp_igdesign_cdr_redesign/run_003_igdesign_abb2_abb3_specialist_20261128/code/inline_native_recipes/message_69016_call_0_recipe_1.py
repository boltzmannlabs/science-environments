import json,pandas as pd
R='/home/boltzmann10/new_agent_scienece_env/antibody_design/task_016_tslp_igdesign_cdr_redesign/run_001_subagent_20261128T051639Z/tslp_results'
m=json.load(open(R+'/metrics.json'))
s=pd.read_csv(R+'/shortlist.csv'); b=pd.read_csv(R+'/benchmark_comparison.csv'); c=pd.read_csv(R+'/candidates.csv')
print('task',m['task_id'],'run',m['run_id'])
print('candidates',len(c),'scopes',c.scope.value_counts().to_dict())
print('shortlist',len(s),'designed ranked',len(s[s.scope!='positive_control']))
print('benchmark rows',len(b),'supports_match',(b.verdict=='supports_match').sum(),'protocol_difference',(b.verdict=='protocol_difference').sum())
print('AAR 1shot HCDR123',m['aar_results']['HCDR123']['one_shot']['mean_aar'],'best100',m['aar_results']['HCDR123']['best_of_100']['max_mean_aar'])
