import sqlite3,json
p='/home/boltzmann10/new_agent_scienece_env/antibody_design/task_015_il36r_igdesign_cdr_redesign/run_001_subagent_20261128T051639Z/alternatives_20261128T170632Z/.execution/ledger.sqlite3'
c=sqlite3.connect(p)
for sid in ['DESIGN_A','DESIGN_B']:
    r=c.execute("select state,evidence,spec from stages where id=?",(sid,)).fetchone()
    e=json.loads(r[1]); print(sid,r[0],[(x['id'],x.get('value')) for x in e.get('endpoints',[])])
