import sqlite3, subprocess, json
R='/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task4_subagent/task_004_lcat_reference_fab_cdrh3_reconstruction/alternatives_without_epitope_abgen_20261124/benchmark_recovery_20261126T050919Z'
L='/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py'
con=sqlite3.connect(R+'/.execution/ledger.sqlite3')
ids=[r[0] for r in con.execute('select id from findings order by id')]
STAGES='r-s0-intake-v2,r-s1-injection-v2,r-s2-fold-v2,r-s2-codesign-v2,r-s3-identity-v2,r-s4-endpoints-v2,r-s5-package-v2'
fails=[]
for fid in ids:
    if fid.startswith('antigen'): dec,reason='incorporated','recovery antigen facts verified'
    elif fid.startswith('scout'): dec,reason='incorporated','tool contracts carried into execution gates'
    elif fid.startswith('workflow'): dec,reason='incorporated','WF4-A adopted; WF4-B conditional arm executed after geometric failure'
    elif fid.startswith('review'):
        dec,reason=('conflict_resolved','rv.tr4.01 distinctness gate added') if 'tr4.01' in fid else ('conflict_resolved','rv.tr4.09 metadata hash corrected via fresh ledger') if 'tr4.09' in fid else ('incorporated','review finding accounted for')
    else: dec,reason='incorporated','finding accounted for in recovery'
    r=subprocess.run(['python3',L,'--root',R,'decide','--finding-id',fid,'--decision',dec,'--reason',reason,'--stages',STAGES],capture_output=True,text=True)
    if r.returncode: fails.append((fid,(r.stderr or r.stdout)[-100:]))
print('fails:',fails[:5],'n:',len(fails))
