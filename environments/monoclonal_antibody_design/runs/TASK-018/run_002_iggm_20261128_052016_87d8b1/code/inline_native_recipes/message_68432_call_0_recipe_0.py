import json, pathlib
V=pathlib.Path('/home/boltzmann10/new_agent_scienece_env/antibody_design/task_018_iggm_paired_cdr_sequence_structure_codesign/run_001_subagent_20261128T051639Z_ledger_v2')
p=json.loads((V/'plan.json').read_text())
for s in p['stages']:
 s['parameters']={**s['parameters'],'stage_id':s['id']}
(V/'plan.json').write_text(json.dumps(p,indent=2)+'\n')
print('added distinct stage_id to params')
