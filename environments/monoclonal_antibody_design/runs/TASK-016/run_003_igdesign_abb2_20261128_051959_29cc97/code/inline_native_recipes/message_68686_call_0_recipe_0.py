import sys,json
RUN='/home/boltzmann10/new_agent_scienece_env/antibody_design/task_016_tslp_igdesign_cdr_redesign/run_001_subagent_20261128T051639Z'
sys.path.insert(0,RUN+'/code')
import compute_scrmsd as cs
res={}
for pred in ('esmfold','abb2','abb3','abb3lm'):
    r=cs.score_predictor(pred); res[pred]=r
    ref=r.get('reference',{})
    print(pred,'n=',len(r),'ref=',{k:round(v,3) for k,v in ref.items() if isinstance(v,float)},
          'errors=',sum(1 for v in r.values() if 'error' in v))
open(RUN+'/raw/scrmsd_all_r1.json','w').write(json.dumps(res,indent=2))
