import json, hashlib, os
ROOT='/home/boltzmann10/new_agent_scienece_env/antibody_design/task_015_il36r_igdesign_cdr_redesign/run_001_subagent_20261128T051639Z'
PHASE=ROOT+'/alternatives_20261128T170632Z'
# restore exact original bytes by reverting frozen_at to the value in the frozen hash
d=json.load(open(PHASE+'/configs/frozen_settings.json')); d.pop('frozen_at_note',None); d['frozen_at']='2026-11-28T17:30:00Z'
open(PHASE+'/configs/frozen_settings.json','w').write(json.dumps(d,indent=2)+'\n')
print('restored hash',hashlib.sha256(open(PHASE+'/configs/frozen_settings.json','rb').read()).hexdigest())
note={'at':'2026-11-28T17:39:39+00:00','kind':'provenance_note',
 'text':'The value frozen_at="2026-11-28T17:30:00Z" in configs/frozen_settings.json (plan-hash 2710137003...) was an approximate pre-measurement label, not a verified UTC instant. Real UTC at plan freeze was between 17:22 (scope amendment) and 17:39 (this note); exact plan-import time is in ledger event log. No scientific setting, budget, seed or endpoint depended on that label; it is not used as evidence. The file bytes were preserved to keep the frozen plan input hash valid.'}
open(PHASE+'/research/freeze_timestamp_note.json','w').write(json.dumps(note,indent=2)+'\n')
