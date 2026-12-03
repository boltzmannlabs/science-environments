import sqlite3,json
R='/home/boltzmann10/new_agent_scienece_env/antibody_design/task_016_tslp_igdesign_cdr_redesign/run_001_subagent_20261128T051639Z'
c=sqlite3.connect(R+'/.execution/ledger.sqlite3')
print('stages by state:',dict(c.execute('select state,count(*) from stages group by state').fetchall()))
print('findings',c.execute('select count(*) from findings').fetchone()[0],'decided',c.execute('select count(*) from findings where decision is not null').fetchone()[0])
print('returns',c.execute('select count(*) from returns').fetchone()[0],'review',c.execute('select count(*) from meta where key=?',('review',)).fetchone()[0])
