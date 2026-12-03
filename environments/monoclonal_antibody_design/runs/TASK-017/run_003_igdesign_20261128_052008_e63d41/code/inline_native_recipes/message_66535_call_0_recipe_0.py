import json, hashlib
from sci_tools import write_file
root='/home/boltzmann10/new_agent_scienece_env/antibody_design/task_017_tnfrsf9_igdesign_cdr_redesign/run_001_subagent_20261128T051639Z'
def sha(p): return hashlib.sha256(open(p,'rb').read()).hexdigest()
arts=[]
for p in ['runs/hcdr3_only/configs/hcdr3_only.yaml','runs/hcdr123/configs/hcdr123.yaml','inputs/execution_records/verified_inputs.json']:
    arts.append({'path':p,'sha256':sha(root+'/'+p),'size':len(open(root+'/'+p,'rb').read())})
ev={'outcome':'success','summary':'Verified all pinned input hashes, resolved 6MI2 chain map (A=VH,B=VL,C=antigen), froze IMGT CDR masks and both IgDesign configs before any generation; checkpoint generality caveat recorded.',
 'artifacts':arts,
 'endpoints':[{'id':'E01','status':'computed','definition':'Identity/validity: verified Utomilumab VH/VL pair, TNFRSF9 antigen and 6MI2 chain map; categorical PASS/FAIL frozen before generation.','control_id':'source_csv_6MI2','evidence_path':'inputs/execution_records/verified_inputs.json','value':'PASS'}]}
p=root+'/research/evidence_PREP.json'; write_file(p,json.dumps(ev,indent=2)+'\n'); print('evidence sha',sha(p))
