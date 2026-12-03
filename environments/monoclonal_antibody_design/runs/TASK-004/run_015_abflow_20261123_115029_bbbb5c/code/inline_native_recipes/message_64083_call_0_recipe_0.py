import json, sqlite3
R='/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task4_subagent/task_004_lcat_reference_fab_cdrh3_reconstruction/alternatives_without_epitope_abgen_20261124/benchmark_recovery_20261126T050919Z'
d=json.load(open(R+'/result_review_fresh_postval.json'))
print('findings:')
for f in d['findings']:
    print(' -',f.get('id'),'|',f.get('severity') or f.get('status'),'|',str(f.get('summary') or f.get('description') or '')[:90])
print('blockers:',json.dumps(d.get('blockers'))[:300])
con=sqlite3.connect(R+'/.execution/ledger.sqlite3')
print('\nledger tables:',[r[0] for r in con.execute("select name from sqlite_master where type='table'")])
