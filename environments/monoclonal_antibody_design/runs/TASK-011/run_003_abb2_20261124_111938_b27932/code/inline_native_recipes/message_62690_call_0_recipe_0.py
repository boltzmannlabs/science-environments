import json, sqlite3
REC='/home/boltzmann10/new_agent_scienece_env/antibody_design/task_011_il17a_igdesign_cdr_redesign/benchmark_recovery_20261126T050919Z'
con=sqlite3.connect(REC+'/.execution/ledger.sqlite3')
plan=json.loads(con.execute("select value from meta where key='plan'").fetchone()[0])
for e in plan['endpoints']:
    print(e['id'],'|',e['control_id'])
    print('  def:',repr(e['definition']) if isinstance(e['definition'],str) else json.dumps(e['definition']))
