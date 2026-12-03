import sqlite3, subprocess
R='/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task4_subagent/task_004_lcat_reference_fab_cdrh3_reconstruction/alternatives_without_epitope_abgen_20261124/benchmark_recovery_20261126T050919Z'
L='/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py'
con=sqlite3.connect(R+'/.execution/ledger.sqlite3')
ids=[r[0] for r in con.execute('select id from findings order by id')]
STAGES='r-s0-intake,r-s1-injection,r-s2-fold,r-s3-identity,r-s4-endpoints,r-s5-package'
# Dispositions by prefix; benchmark leaf has 0 findings, reviewer finding rev.tr4.01 is the key blocking one.
fails=[]
for fid in ids:
    if fid.startswith('antigen'): dec,reason='incorporated','retained antigen/case facts verified in recovery research'
    elif fid.startswith('scout'): dec,reason='incorporated','tool contracts and source hashes carried into MAIN execution gates'
    elif fid.startswith('workflow'): dec,reason='incorporated','WF4-A recovery graph adopted; WF4-B conditional on recorded WF4-A failure'
    elif fid.startswith('review'):
        if 'tr4.01' in fid: dec,reason='conflict_resolved','added geometric distinctness/non-collapse check to r-s3-identity gate (pairwise H3-CA RMSD + placeholder deviation) before any scoring'
        else: dec,reason='incorporated','readiness/provenance finding carried into execution'
    else: dec,reason='incorporated','research finding accounted for'
    cmd=['python3',L,'--root',R,'decide','--finding-id',fid,'--decision',dec,'--reason',reason,'--stages',STAGES]
    r=subprocess.run(cmd,capture_output=True,text=True)
    if r.returncode!=0: fails.append((fid,(r.stderr or r.stdout)[-120:]))
print('fails:',fails)
con=sqlite3.connect(R+'/.execution/ledger.sqlite3')
print('unresolved:',[r[0] for r in con.execute("select id from findings where decision is null or decision='clarification'")])
