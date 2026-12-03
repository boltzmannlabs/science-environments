import json
for lane in ['wf1_abflow','wf2_diffab','wf3_antibmpnn']:
    m=json.load(open(f'runs/{lane}/candidates_freeze.json'))
    keys=list(m.keys())
    print(lane, 'top-level keys:', keys[:12])
