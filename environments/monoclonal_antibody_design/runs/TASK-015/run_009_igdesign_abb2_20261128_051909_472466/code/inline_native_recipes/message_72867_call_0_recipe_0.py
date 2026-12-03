import json, hashlib, sqlite3
ROOT='/home/boltzmann10/new_agent_scienece_env/antibody_design/task_015_il36r_igdesign_cdr_redesign/run_001_subagent_20261128T051639Z'
PHASE=ROOT+'/alternatives_20261128T170632Z'
def sha(p): return hashlib.sha256(open(p,'rb').read()).hexdigest()
c=sqlite3.connect(PHASE+'/.execution/ledger.sqlite3')
for sid,spec in c.execute("select id,spec from stages where id='ALT_PREP'"):
    s=json.loads(spec); print('plan input hash',s['inputs'][0]['sha256'])
print('current file hash',sha(PHASE+'/configs/frozen_settings.json'))
