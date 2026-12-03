import json, hashlib
d = json.load(open('/home/boltzmann10/.sci/subagent-runs/sa-0-a61b0a87.json'))
s = d['result']['summary']
# The coordinator's verbatim consolidated record is embedded in its final summary text
i = s.find('{"schema_version"')
print('marker at', i)
dec = json.JSONDecoder()
obj, end = dec.raw_decode(s, i)
print('parsed keys:', sorted(obj.keys()))
print('worker:', obj.get('worker'), '| native:', obj.get('native_run_id'), '| run:', obj.get('run_id'), '| phase:', obj.get('phase'), '| status:', obj.get('status'))
print('findings:', len(obj.get('findings', [])), '| child_returns:', len(obj.get('child_returns', [])))
raw = s[i:end]
h = hashlib.sha256(raw.encode()).hexdigest()
print('sha256 verbatim slice:', h)
out = '/home/boltzmann10/new_agent_scienece_env/antibody_design/task_010_chimera_epitope_conditioned_cdr_design/research/coordinator_research_001.json'
with open(out, 'w') as f:
    f.write(raw)
print('saved', out)
# also print finding IDs and child_returns summary
for f_ in obj.get('findings', []):
    print('F:', f_.get('finding_id'), '|', f_.get('claim', '')[:110])
print(json.dumps(obj.get('child_returns', []), indent=1)[:1200])