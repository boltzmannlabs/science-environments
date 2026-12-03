import json, sqlite3, hashlib
REC='/home/boltzmann10/new_agent_scienece_env/antibody_design/task_011_il17a_igdesign_cdr_redesign/benchmark_recovery_20261126T050919Z'
con=sqlite3.connect(REC+'/.execution/ledger.sqlite3')
plan=json.loads(con.execute("select value from meta where key='plan'").fetchone()[0])
print('plan stages:',[s['id'] for s in plan['stages']])
# Can we build a new plan with an extra stage and import via replace-stage? No; frozen.
# Check invalidate on S_target_blocker (endpoint ep_target_blocker) - replacement would need same endpoint.
for s in plan['stages']:
    print(s['id'],'outputs',[o['path'] for o in s['outputs']],'eps',s['required_endpoints'])
