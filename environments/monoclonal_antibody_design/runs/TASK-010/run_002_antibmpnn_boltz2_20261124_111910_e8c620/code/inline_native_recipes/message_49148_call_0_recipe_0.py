import json, hashlib
d = json.load(open('/home/boltzmann10/.sci/subagent-runs/sa-0-a61b0a87.json'))
res = d['result']
def walk(o, path=''):
    if isinstance(o, dict):
        for k, v in o.items():
            walk(v, path + '/' + k)
    elif isinstance(o, list):
        print(path, 'LIST len', len(o))
        if o: print('  [0]:', str(o[0])[:200])
    else:
        s = str(o)
        print(path, '=', s[:120] + ('...' if len(s) > 120 else ''), f'({len(s)} chars)')
walk(res)