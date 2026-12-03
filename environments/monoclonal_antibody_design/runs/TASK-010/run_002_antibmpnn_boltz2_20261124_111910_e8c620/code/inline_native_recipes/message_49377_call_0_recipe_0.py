import json
p = '/home/boltzmann10/new_agent_scienece_env/antibody_design/task_010_chimera_epitope_conditioned_cdr_design/.execution/plan_v1.json'
d = json.load(open(p))
# SHARED_PREP is used as workflow for prep stages but not declared in workflows list. Add it (and FINAL stage uses SHARED_PREP too).
d['workflows'].insert(0, {
  "id": "SHARED_PREP",
  "objective": "Shared once-only preparation (P0-P4) and final packaging/mirroring used by both design workflows; reused by scientific identity, not repeated science.",
  "run_id": "shared"
})
# 'shared' run_id is not a real run; drop run_id requirement (not checked by ledger anyway)
for w in d['workflows']:
    if w['id']=='SHARED_PREP': w.pop('run_id', None)
json.dump(d, open(p,'w'), indent=2)
print('workflows:', [w['id'] for w in d['workflows']])