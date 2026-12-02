import json, subprocess
R='/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task4_subagent/task_004_lcat_reference_fab_cdrh3_reconstruction/alternatives_without_epitope_abgen_20261124/benchmark_recovery_20261126T050919Z'
L='/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py'
p=R+'/research/ledger_imports/benchmark_tr4.json'
d=json.load(open(p))
d['status']='completed'
d['import_note']+=" status='completed' imputed by MAIN from the specialist's verified completed handoff (sa-2-1e7c939e, content present); metadata only, no scientific claim added."
json.dump(d,open(p,'w'),indent=1)
r=subprocess.run(['python3',L,'--root',R,'import-return','--file','research/ledger_imports/benchmark_tr4.json'],capture_output=True,text=True,cwd=R)
print('benchmark import:',r.stdout.strip() or r.stderr.strip()[-200:])
import sqlite3
con=sqlite3.connect(R+'/.execution/ledger.sqlite3')
print('returns:',con.execute('select count(*) from returns').fetchone()[0],'findings:',con.execute('select count(*) from findings').fetchone()[0])
for r0 in con.execute('select worker,phase from returns'): print(' ',r0)
