import json
p = '/home/boltzmann10/new_agent_scienece_env/antibody_design/task_010_chimera_epitope_conditioned_cdr_design/.execution/plan_v1.json'
d = json.load(open(p))
for e in d['endpoints']:
    print(e['id'], '| def:', bool(e.get('definition')), '| ctrl:', e.get('control_id'))
# The control EP itself has control_id set to itself? EP_CTRL_NATIVE_RECON.control_id = 'EP_CTRL_NATIVE_RECON' -> that's fine (self)
# Check condition: not e.get('definition') or not e.get('control_id') — all have both... unless required:false key problem? no.
print('all endpoints have definition+control:', all(e.get('definition') and e.get('control_id') for e in d['endpoints']))