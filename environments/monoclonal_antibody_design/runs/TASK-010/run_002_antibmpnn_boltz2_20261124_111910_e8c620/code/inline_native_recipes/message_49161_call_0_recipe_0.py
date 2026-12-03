import json
src = '/home/boltzmann10/new_agent_scienece_env/antibody_design/task_010_chimera_epitope_conditioned_cdr_design/research/coordinator_research_001.json'
obj = json.load(open(src))
# Build the receipt-metadata file with only documented keys
receipt = {k: obj[k] for k in ('child_returns','parent_findings','parent_artifacts','parent_blockers','next_action','native_run_id','parent_native_run_id') if k in obj}
out = '/home/boltzmann10/new_agent_scienece_env/antibody_design/task_010_chimera_epitope_conditioned_cdr_design/research/coordinator_receipt_research_001.json'
json.dump(receipt, open(out,'w'), indent=2, sort_keys=True)
print('receipt keys:', sorted(receipt.keys()))
# check whether leaf records have parent_findings etc. — peek at one record's keys
leaf = json.load(open('/home/boltzmann10/new_agent_scienece_env/antibody_design/task_010_chimera_epitope_conditioned_cdr_design/research/antigen/antigen_research_001.json'))
print('leaf keys:', sorted(leaf.keys()))