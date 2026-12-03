import json, hashlib
ROOT='/home/boltzmann10/new_agent_scienece_env/antibody_design/task_015_il36r_igdesign_cdr_redesign/run_001_subagent_20261128T051639Z'
panel=json.load(open(ROOT+'/results/il36r_results/raw/boltz2_panel.json'))
reqs=[]
for p in panel:
    vh,vl=p['vh'],p['vl']
    assert len(vh)==119 and len(vl)==108 and set(vh)<=set('ACDEFGHIKLMNPQRSTVWY') and set(vl)<=set('ACDEFGHIKLMNPQRSTVWY')
    reqs.append({'member_id':p['member_id'],'job_name':'Boltz2','experiment_data':{
        'Protein_Sequences':[vh,vl],'DNA_Sequences':[],'RNA_Sequences':[],'SMILES':[]}})
out=ROOT+'/src/inputs/submitted_requests/boltz2_payloads.json'
open(out,'w').write(json.dumps(reqs,indent=2))
print('payloads',len(reqs),'sha',hashlib.sha256(open(out,'rb').read()).hexdigest())
for r in reqs: print(r['member_id'],[len(s) for s in r['experiment_data']['Protein_Sequences']])
