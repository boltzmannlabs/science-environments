import json
ROOT='/home/boltzmann10/new_agent_scienece_env/antibody_design/task_015_il36r_igdesign_cdr_redesign/run_001_subagent_20261128T051639Z'
p=ROOT+'/src/inputs/submitted_requests/boltz2_job_map.json'; d=json.load(open(p))
d.update({'antibmpnn_hcdr123_top1':'6b0a6fc9875caafbc1f0ab48','antibmpnn_hcdr123_top2':'6b0a6fd7875caafbc1f0ab53','antibmpnn_hcdr123_top3':'6b0a6fe51353028215fd9d5e'})
open(p,'w').write(json.dumps(d,indent=2))
panel={x['member_id']:x for x in json.load(open(ROOT+'/results/il36r_results/raw/boltz2_panel.json'))}
reqs={x['member_id']:x for x in json.load(open(ROOT+'/src/inputs/submitted_requests/boltz2_payloads.json'))}
print('job map:',len(d),'panel:',len(panel))
for mid,doc in d.items():
    s=reqs[mid]['experiment_data']['Protein_Sequences']
    assert s==[panel[mid]['vh'],panel[mid]['vl']],f'{mid} payload/panel mismatch!'
print('ALL 13 submitted sequences match panel file byte-for-byte')
