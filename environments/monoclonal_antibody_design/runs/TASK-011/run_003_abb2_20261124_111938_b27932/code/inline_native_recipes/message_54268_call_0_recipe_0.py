import json, sqlite3, hashlib, os
R='/home/boltzmann10/new_agent_scienece_env/antibody_design/task_011_il17a_igdesign_cdr_redesign'
con=sqlite3.connect(R+'/.execution/ledger.sqlite3'); con.row_factory=sqlite3.Row
for r in con.execute("select id,state,job_id,evidence from stages order by id"):
    print(r['id'], r['state'], 'evidence=', 'NULL' if r['evidence'] is None else len(r['evidence']), 'job=',r['job_id'])
print('=== jobs table')
for r in con.execute("select * from jobs"): print(tuple(r))
plan=json.load(open(R+'/.execution/plan.json'))
print('=== endpoint definitions full')
for e in plan['endpoints']: print(e['id'],'| control:',e.get('control_id'),'| def:',e['definition'])
