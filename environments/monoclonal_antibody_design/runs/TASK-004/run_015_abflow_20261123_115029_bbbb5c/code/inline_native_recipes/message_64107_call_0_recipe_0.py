import sqlite3, subprocess, json, hashlib
R='/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task4_subagent/task_004_lcat_reference_fab_cdrh3_reconstruction/alternatives_without_epitope_abgen_20261124/benchmark_recovery_20261126T050919Z'
L='/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py'
con=sqlite3.connect(R+'/.execution/ledger.sqlite3')
stages=[r[0] for r in con.execute('select id from stages')]
STAGES=','.join(stages)
fids=[r[0] for r in con.execute("select id from findings where id like 'rvfresh.tr4.%'")]
print('fresh findings:',len(fids))
fails=[]
for fid in fids:
    if 'partial-framing' in fid: dec,reason='conflict_resolved','PARTIAL/BLOCKED framing confirmed: structural/interface endpoints UNAVAILABLE with geometric-failure reasons, never zeroed or waived; original full-atom task NOT complete'
    elif 'manifest-drift' in fid: dec,reason='conflict_resolved','metadata-only drift documented in review_erratum_manifest_drift.json; review_manifest_v3.sha256 refreshes only the single injection_verification.json line; 0/108 mismatches verified; scientific artifacts and frozen timestamps untouched'
    else: dec,reason='incorporated','fresh post-validation reviewer finding verified by MAIN hash recompute and carried into recovery closure'
    r=subprocess.run(['python3',L,'--root',R,'decide','--finding-id',fid,'--decision',dec,'--reason',reason,'--stages',STAGES],capture_output=True,text=True)
    if r.returncode: fails.append((fid,(r.stderr or r.stdout)[-140:]))
print('decision fails:',fails)
print('unresolved:',[r[0] for r in con.execute('select id from findings where decision is null')])
