import json
p='/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_13_18_20261128T051639Z/task18_subagent/research_records/run_001_subagent_20261128T051639Z/protocol_8tbq_endpoints.json'
d=json.load(open(p))
print('TOP KEYS:',list(d.keys()))
print(json.dumps({k:v for k,v in d.items() if k!='endpoint_table'},indent=2)[:9000])
