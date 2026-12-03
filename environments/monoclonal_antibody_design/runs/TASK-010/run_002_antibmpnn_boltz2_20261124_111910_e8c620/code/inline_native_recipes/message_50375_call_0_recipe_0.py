import json
R='/home/boltzmann10/new_agent_scienece_env/antibody_design/task_010_chimera_epitope_conditioned_cdr_design'
ev=json.load(open(R+'/work/p4_v2/p4_evidence.json'))
plan=json.load(open(R+'/.execution/plan_v1.json'))
defs={e['id']:e for e in plan['endpoints']}
ep=ev['endpoints'][0]
ep['definition']=defs['EP_CTRL_NATIVE_RECON']['definition']
ep['control_id']=defs['EP_CTRL_NATIVE_RECON']['control_id']
json.dump(ev,open(R+'/work/p4_v2/p4_evidence.json','w'),indent=2); print('ok')
