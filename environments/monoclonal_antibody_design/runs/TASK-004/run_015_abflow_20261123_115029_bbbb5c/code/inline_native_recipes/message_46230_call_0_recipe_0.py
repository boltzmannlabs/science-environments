# CRITICAL exposure check for wf2_diffab pool: 'native H3 backbone...' input_format_consumed was cut off. Read fully.
import json
ROOT='/home/boltzmann10/MONOCLONAL_SUBAGENT/task_004_lcat_reference_fab_cdrh3_reconstruction/runs'
d=json.load(open(f'{ROOT}/wf2_diffab/candidates_freeze.json'))
print('input_format_consumed:',d['input_format_consumed'])
print()
print('native_cdrh3_recorded:',d['native_cdrh3_recorded'])
print('designed_cdrh3_field_note:',d['designed_cdrh3_field_note'])
# candidate paths exist?
import os
cands=d['candidates']
missing=[c['path'] for c in cands if not os.path.exists(c['path'])]
print('candidates:',len(cands),'missing files:',len(missing))
# Also check wf1: it reused prior abflow run (pose-blind H3 co-design)
d1=json.load(open(f'{ROOT}/wf1_abflow/candidates_freeze.json'))
print()
print('wf1 excluded field:',json.dumps(d1.get('excluded'))[:200])
