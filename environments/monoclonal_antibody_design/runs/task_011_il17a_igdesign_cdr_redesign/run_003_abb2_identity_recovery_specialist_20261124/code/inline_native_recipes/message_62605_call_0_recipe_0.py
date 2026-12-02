import json,sqlite3
R='/home/boltzmann10/new_agent_scienece_env/antibody_design/task_011_il17a_igdesign_cdr_redesign/benchmark_recovery_20261126T050919Z'
con=sqlite3.connect(R+'/.execution/ledger.sqlite3')
t=json.loads(con.execute("select value from meta where key='task'").fetchone()[0])
print(json.dumps(t,indent=1))
