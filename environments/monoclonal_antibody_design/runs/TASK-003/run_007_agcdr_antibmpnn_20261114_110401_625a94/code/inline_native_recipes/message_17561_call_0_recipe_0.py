from sci_tools import json_parse, shell_quote, retry
import json

payloads = json.load(open('/home/boltzmann10/new_agent_scienece_env/science-environments/environments/antibody_design/src/task_003_pd1_framework_guided_cdr_design/runs/run_001/candidates/boltz2_payloads.json'))
# Write the 5 submission payload JSONs to disk for tool_call use
out = {}
for rank, seqs in payloads['cands'].items():
    p = [payloads['pd1'], seqs['VH'], seqs['VL']]
    out[rank] = p
    print(rank, 'VH len', len(seqs['VH']), 'VL len', len(seqs['VL']))
json.dump(out, open('/home/boltzmann10/.sci/cache/scratch/task003_paper/boltz2_cands.json','w'), indent=0)
print('saved')
