import json, hashlib
d = json.load(open('/home/boltzmann10/.sci/subagent-runs/sa-0-a61b0a87.json'))
res = d['result']
print('status', d['status'], 'specialist', d['specialist'])
print('result type:', type(res))
s = res if isinstance(res, str) else json.dumps(res)
print('len', len(s))
# the coordinator's verbatim consolidated JSON is embedded in result text
i = s.find('{"schema_version"')
print('marker at', i)
if i >= 0:
    dec = json.JSONDecoder()
    obj, end = dec.raw_decode(s, i)
    print('parsed keys:', list(obj.keys()))
    print('worker:', obj.get('worker'), 'native_run_id:', obj.get('native_run_id'), 'run_id:', obj.get('run_id'), 'phase:', obj.get('phase'))
    print('findings:', len(obj.get('findings',[])), 'child_returns:', len(obj.get('child_returns',[])))
    out = '/home/boltzmann10/new_agent_scienece_env/antibody_design/task_010_chimera_epitope_conditioned_cdr_design/research/coordinator_research_001.json'
    with open(out, 'w') as f:
        json.dump(obj, f, indent=2, sort_keys=True)
    raw = s[i:end]
    print('sha256 of verbatim slice:', hashlib.sha256(raw.encode()).hexdigest())
    print('saved to', out)