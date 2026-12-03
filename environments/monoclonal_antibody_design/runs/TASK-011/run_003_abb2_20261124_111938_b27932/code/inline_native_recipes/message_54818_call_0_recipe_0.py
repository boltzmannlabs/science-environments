import json, sqlite3
R='/home/boltzmann10/new_agent_scienece_env/antibody_design/task_011_il17a_igdesign_cdr_redesign'
con=sqlite3.connect(R+'/.execution/ledger.sqlite3')
s=json.loads(con.execute("select spec from stages where id='S_benchmark_comparison_v3'").fetchone()[0])
for a in s['inputs']: print(a.get('from_stage'), a['path'])
print('outputs',[o['path'] for o in s['outputs']])
