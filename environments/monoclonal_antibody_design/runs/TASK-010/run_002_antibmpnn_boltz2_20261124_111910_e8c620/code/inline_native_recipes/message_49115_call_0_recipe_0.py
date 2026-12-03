import re, json, hashlib
log = open('/home/boltzmann10/.sci/cache/delegation/live/deleg_2c6853f3/task-0.log').read()
lines = log.split('\n')
# Find the coordinator consolidation line (15:28:01) containing the full JSON record
cand = None
for ln in lines:
    if 'Consolidating the package now' in ln:
        cand = ln
        break
print('found line:', bool(cand), 'len', len(cand) if cand else 0)
# Extract JSON object: find first '{"schema_version"' occurrence
i = cand.find('{"schema_version"')
if i < 0:
    # try decoder on substring
    print('no direct marker')
else:
    dec = json.JSONDecoder()
    obj, end = dec.raw_decode(cand, i)
    print('parsed ok, keys:', list(obj.keys()))
    print('worker:', obj.get('worker'), 'run:', obj.get('run_id'), 'native:', obj.get('native_run_id'))
    print('n findings:', len(obj.get('findings', [])))
    h = hashlib.sha256(json.dumps(obj, sort_keys=True).encode()).hexdigest()
    print('sha256 of canonical json:', h)
    out = '/home/boltzmann10/new_agent_scienece_env/antibody_design/task_010_chimera_epitope_conditioned_cdr_design/research/coordinator_research_001.json'
    with open(out, 'w') as f:
        json.dump(obj, f, indent=2, sort_keys=True)
    print('saved raw record to', out)
    print(json.dumps({k: obj[k] for k in obj if k not in ('findings',)}, indent=1)[:1500])