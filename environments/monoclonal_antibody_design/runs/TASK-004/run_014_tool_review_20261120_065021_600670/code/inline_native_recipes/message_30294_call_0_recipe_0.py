import json, hashlib, os
base = 'lcat_results'
state = json.load(open('runs/phase3_eval/state.json'))
for f, expected in state['bundle_files'].items():
    p = os.path.join(base, f)
    h = hashlib.sha256(open(p,'rb').read()).hexdigest()
    print(f, 'MATCH' if h == expected else f'MISMATCH {h}')
print('stage:', state['stage'])
