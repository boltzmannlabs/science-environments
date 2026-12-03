import sqlite3, json
R='/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task4_subagent/task_004_lcat_reference_fab_cdrh3_reconstruction/alternatives_without_epitope_abgen_20261124/benchmark_recovery_20261126T050919Z'
con=sqlite3.connect(R+'/.execution/ledger.sqlite3')
print('fresh return present:',bool(con.execute("select 1 from returns where run_id='sa-0-3f71b7b4'").fetchone()))
print('coordinator/parent noted in import:', 'sa-0-d19e5ae5' in open(R+'/execution/fresh_review_return_import.json').read())
print('fresh findings/dispositions:',[(r[0],r[1]) for r in con.execute("select id, json_extract(payload,'$.decision') from findings where id like 'rvfresh.tr4.%'")][:12])
print('unresolved total:',con.execute("select count(*) from findings where decision is null").fetchone()[0])
# monitor gate file
import os
mp=R+'/monitor/latest.json'
print('monitor file exists:',os.path.exists(mp))
if os.path.exists(mp): print(open(mp).read()[:400])
