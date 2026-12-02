import json
R='/home/boltzmann10/new_agent_scienece_env/science-environments/environments/antibody_design/src/task_008_egfr_scfv_design/run_001/inputs/shared'
ref=json.load(open(f'{R}/reference.json'))
print('top keys:', list(ref.keys()))
def find(o, path=''):
    if isinstance(o, dict):
        for k, v in o.items():
            if isinstance(v, str) and len(v) in range(100, 130) and 'S' in v and 'V' in v:
                print(path + '/' + k, 'len', len(v), v[:40])
            else:
                find(v, path + '/' + k)
find(ref)
