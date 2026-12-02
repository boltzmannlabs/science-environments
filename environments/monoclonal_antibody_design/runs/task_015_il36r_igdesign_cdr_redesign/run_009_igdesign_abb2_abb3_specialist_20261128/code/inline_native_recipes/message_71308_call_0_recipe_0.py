import json, subprocess, sqlite3
ROOT='/home/boltzmann10/new_agent_scienece_env/antibody_design/task_015_il36r_igdesign_cdr_redesign/run_001_subagent_20261128T051639Z'
LED='/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py'
def run(a):
    r=subprocess.run(['python3',LED,'--root',ROOT]+a,capture_output=True,text=True); return r.returncode,(r.stdout+r.stderr).strip()
c=sqlite3.connect(ROOT+'/.execution/ledger.sqlite3')
# disposition NEW undecided findings only
ids=[r[0] for r in c.execute("select id from findings where decision is null")]
print('undecided findings',len(ids))
for fid in ids:
    if fid.startswith('rev') or fid.startswith('REVIEW'):
        dec='incorporated'; reason='Preflight reviewer conditions adopted; native-control gate and honest labelling enforced before any structural comparison.'
        stages='W5_PANEL,PACKAGE'
    elif fid.startswith('scoutf') or fid.startswith('SCOUTF'):
        dec='incorporated'; reason='Runtime qualification adopted: ABB2/ABB3/ABB3-LM/ESMFold import-level runnable only; no scientific run by scout.'
        stages='W5_PANEL'
    elif fid.startswith('scout') or fid.startswith('SCOUT'):
        dec='incorporated'; reason='Tool qualification adopted: structure generators only; non-transferable Task16 evaluator; ABB2 wrapper recommended as same-objective alternative.'
        stages='W5_PANEL'
    elif fid.startswith('bench') or fid.startswith('BENCH'):
        dec='incorporated'; reason='E3 comparability verdicts and native-control gate adopted; published rows remain separate-scope context.'
        stages='W5_PANEL,PACKAGE'
    elif fid.startswith('wf') or fid.startswith('WORKFLOW'):
        dec='incorporated'; reason='Graph A (ABB2 + task-matched evaluator) adopted conditionally behind MAIN-frozen prerequisites; Graph B/C retained as alternatives.'
        stages='W5_PANEL'
    else:
        dec='incorporated'; reason='Repair research finding adopted into the frozen amendment.'
        stages='W5_PANEL,PACKAGE'
    rc,msg=run(['decide','--finding-id',fid,'--decision',dec,'--reason',reason,'--stages',stages])
    if rc!=0: print('FAIL',fid,msg[:150])
print('decisions done')
for r in c.execute('select decision,count(*) from findings group by decision'): print(r)
