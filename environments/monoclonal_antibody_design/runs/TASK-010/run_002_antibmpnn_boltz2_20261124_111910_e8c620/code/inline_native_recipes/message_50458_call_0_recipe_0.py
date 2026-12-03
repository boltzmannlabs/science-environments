import json
R='/home/boltzmann10/new_agent_scienece_env/antibody_design/task_010_chimera_epitope_conditioned_cdr_design'
p=R+'/.execution/w1s1_replacement.json'
new=json.load(open(p))
# fix role names to match original: designed_pdbs, receipt
new['outputs']=[
 {"path":"runs_w1_v2/diffab_design_manifest.json","role":"designed_pdbs"},
 {"path":"runs_w1_v2/design_receipt.json","role":"receipt"}]
json.dump(new, open(p,'w'), indent=2)
print('roles fixed:', [o['role'] for o in new['outputs']])