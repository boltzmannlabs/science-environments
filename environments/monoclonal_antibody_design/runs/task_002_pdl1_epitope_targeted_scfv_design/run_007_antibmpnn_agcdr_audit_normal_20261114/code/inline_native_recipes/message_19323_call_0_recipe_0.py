import json
d = json.load(open('/home/boltzmann10/Agent-Scientist/plugins/boltzmann/skills/boltzmann-tools/references/tool-contracts.v1.json'))
# find AntiBMPNN contract
def find(o, key, path=''):
    if isinstance(o, dict):
        for k, v in o.items():
            if 'antibmpnn' in str(k).lower():
                print('FOUND at', path + '/' + k)
                print(json.dumps(v)[:2000])
                return True
            if find(v, key, path + '/' + str(k)):
                return True
    elif isinstance(o, list):
        for i, v in enumerate(o):
            if find(v, key, f'{path}[{i}]'):
                return True
    return False
find(d, 'antibmpnn')
