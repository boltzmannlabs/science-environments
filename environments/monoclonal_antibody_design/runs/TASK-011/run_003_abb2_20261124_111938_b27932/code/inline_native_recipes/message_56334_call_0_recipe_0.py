import json, sqlite3
R='/home/boltzmann10/new_agent_scienece_env/antibody_design/task_011_il17a_igdesign_cdr_redesign'
con=sqlite3.connect(R+'/.execution/ledger.sqlite3'); con.row_factory=sqlite3.Row
print('=== job receipts (all terminal):')
for r in con.execute('select id,stage,state from jobs'): print(' ',r['state'],r['stage'],r['id'][:60])
print('=== any live stage states (launching/running/waiting_remote):')
n=con.execute("select count(*) from stages where state in ('launching','running','waiting_remote')").fetchone()[0]
print(' ',n)
