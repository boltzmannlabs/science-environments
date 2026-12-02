import json, sqlite3
R='/home/boltzmann10/new_agent_scienece_env/antibody_design/task_011_il17a_igdesign_cdr_redesign'
con=sqlite3.connect(R+'/.execution/ledger.sqlite3'); con.row_factory=sqlite3.Row
r=con.execute("select payload from findings where id=?",('evrev-verdict',)).fetchone()
d=json.loads(r[0]); print(json.dumps(d,indent=1)[:800])
