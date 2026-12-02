import json, hashlib
from sci_tools import write_file
root='/home/boltzmann10/new_agent_scienece_env/antibody_design/task_017_tnfrsf9_igdesign_cdr_redesign/run_001_subagent_20261128T051639Z'
def sha(p): return hashlib.sha256(open(p,'rb').read()).hexdigest()
for sid,res,ep_path in [('GEN_HCDR3_manual','runs/hcdr3_only/results_manual.csv','runs/hcdr3_only/configs/hcdr3_only.yaml'),
                        ('GEN_HCDR123_manual','runs/hcdr123/results_manual.csv','runs/hcdr123/configs/hcdr123.yaml')]:
    ev={'outcome':'success','summary':f'{sid}: IgDesign 100-sample masked reconstruction executed under shared GPU lock with frozen settings; verified CSV registered under a versioned output path after scheduler conversion to manual.',
      'artifacts':[{'path':res,'sha256':sha(root+'/'+res),'size':len(open(root+'/'+res,'rb').read())}],
      'endpoints':[
        {'id':'E01','status':'computed','definition':'Identity/validity: verified Utomilumab VH/VL pair, TNFRSF9 antigen and 6MI2 chain map; categorical PASS/FAIL frozen before generation.','control_id':'source_csv_6MI2','evidence_path':ep_path,'value':'PASS'},
        {'id':'E02','status':'computed','definition':'Sequence validity: edits confined to declared HCDR3-only or HCDR123 mask, entire VL and protected VH framework unchanged, loop lengths retained; zero violations.','control_id':'unmodified_reference','evidence_path':res,'value':'0 mask violations; native loop lengths retained; VL preserved by predict_light_chain=false'}]}
    p=root+f'/research/evidence_{sid}.json'; write_file(p,json.dumps(ev,indent=2)+'\n'); print(sid,sha(p))
