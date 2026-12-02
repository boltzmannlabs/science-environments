import json, sqlite3
R='/home/boltzmann10/new_agent_scienece_env/antibody_design/task_011_il17a_igdesign_cdr_redesign/benchmark_recovery_20261126T050919Z'
con=sqlite3.connect(R+'/.execution/ledger.sqlite3')
for k,v in con.execute('select key,value from meta'):
    print('==',k)
    print(json.dumps(json.loads(v),indent=1)[:2000])
