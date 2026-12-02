import json
R='/home/boltzmann10/new_agent_scienece_env/antibody_design/task_010_chimera_epitope_conditioned_cdr_design'
d=R+'/runs_w2/antibmpnn_inputs'
# reformat to ProteinMPNN jsonl: {"<name>": {"H": [..], "<L>": [...], "<AG>": [...]}}
fixed=[]; chains=[]
for line in open(d+'/fixed_positions.jsonl'):
    e=json.loads(line)
    name=e['pdb'][:-4] if e['pdb'].endswith('.pdb') else e['pdb']
    fixed.append({name: e['fixed']})
for line in open(d+'/chain_id.jsonl'):
    e=json.loads(line)
    name=e['pdb'][:-4] if e['pdb'].endswith('.pdb') else e['pdb']
    chains.append({name: e['chains']})
with open(d+'/fixed_positions_mpnn.jsonl','w') as f:
    for e in fixed: f.write(json.dumps(e)+"\n")
with open(d+'/chain_id_mpnn.jsonl','w') as f:
    for e in chains: f.write(json.dumps(e)+"\n")
print('reformatted', len(fixed), len(chains))
