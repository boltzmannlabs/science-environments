import json
R='/home/boltzmann10/new_agent_scienece_env/antibody_design/task_010_chimera_epitope_conditioned_cdr_design'
p0 = json.load(open(R+'/.execution/p0_replacement.json'))
p0['id'] = 'P0_input_acquisition_v3'
p0['kind'] = 'manual'
p0['parameters']['output_contract'] += '; v3: kind=manual (work already executed once in attempt 2396d83a, rc=0; this record validates preserved artifacts without regeneration)'
# manual kind: no command/resources needed but keep for record
json.dump(p0, open(R+'/.execution/p0_replacement.json','w'), indent=2)
print('v3 written')