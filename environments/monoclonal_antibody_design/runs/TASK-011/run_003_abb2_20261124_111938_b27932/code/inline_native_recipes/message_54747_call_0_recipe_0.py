import json, sqlite3
R='/home/boltzmann10/new_agent_scienece_env/antibody_design/task_011_il17a_igdesign_cdr_redesign'
con=sqlite3.connect(R+'/.execution/ledger.sqlite3')
r=con.execute("select spec from stages where id='S_boltz2_metrics'").fetchone()
s=json.loads(r[0]); print('deps',s['depends_on']); print('inputs',json.dumps(s['inputs'],indent=1))
