import sqlite3, json, os, hashlib
R='/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task4_subagent/task_004_lcat_reference_fab_cdrh3_reconstruction/alternatives_without_epitope_abgen_20261124/benchmark_recovery_20261126T050919Z'
con=sqlite3.connect(R+'/.execution/ledger.sqlite3')
print('stages:',[(r[0],r[1]) for r in con.execute('select id,state from stages')])
print('returns:',con.execute('select count(*) from returns').fetchone()[0])
print('unresolved findings:',[x[0] for x in con.execute("select id from findings where decision is null")])
print('reviews:',con.execute('select count(*) from reviews').fetchone()[0])
for f in ('lcat_results/report_recovery.md','lcat_results/benchmark_comparison_recovery.csv','runs/s9_eval/metrics.json','runs/s9_eval/endpoint_definitions.json','review_manifest_v2.sha256'):
    print('deliverable',f,os.path.getsize(R+'/'+f),'bytes')
