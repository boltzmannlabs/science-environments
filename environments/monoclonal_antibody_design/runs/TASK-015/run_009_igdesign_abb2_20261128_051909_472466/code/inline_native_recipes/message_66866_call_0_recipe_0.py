import json, subprocess, sqlite3
ROOT='/home/boltzmann10/new_agent_scienece_env/antibody_design/task_015_il36r_igdesign_cdr_redesign/run_001_subagent_20261128T051639Z'
LED='/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py'
def run(a):
    r=subprocess.run(['python3',LED,'--root',ROOT]+a,capture_output=True,text=True)
    return r.returncode,(r.stdout+r.stderr).strip()
c=sqlite3.connect(ROOT+'/.execution/ledger.sqlite3')
ids=[r[0] for r in c.execute('select id from findings order by rowid')]
print('findings:',len(ids))
for fid in ids:
    if fid=='REVIEW-R03':
        dec='conflict_resolved'; reason='Independent recount confirms HCDR1 native in all HCDR3-scope rows (121) but varied in the 56 HCDR123 rows; corrected scope will be stated in report.md. Frozen positional masks unaffected.'
        stages='PREP,PACKAGE'
    elif fid=='REVIEW-R02':
        dec='conflict_resolved'; reason='On-disk digests independently recomputed; stale native-write envelope hashes superseded by verified byte identities. No scientific content drift.'
        stages='PREP'
    elif fid=='SCOUT-R01':
        dec='conflict_resolved'; reason='Boltzmann submit/status/upload/download confirmed live in MAIN session 20261128_051909_472466 and boltzmann:tools contract loaded; scout grant gap was session-scoped. W3/W4/W5 eligible.'
        stages='W3_ANTIBMPNN,W4_ANTIBMPNN,W5_PANEL'
    elif fid.startswith('ANTIGEN'):
        dec='incorporated'; reason='Antigen identity, VH/VL pair, CDR positions and construct context adopted; positional masks and native pair frozen in stage manifest.'
        stages='PREP,W1_1SHOT,W2_1SHOT,W5_PANEL'
    elif fid.startswith('SCOUT'):
        dec='incorporated'; reason='Tool shortlist adopted: verified local IgDesign primary, AntiBMPNN/Boltz2 platform for matched endpoints; lower task-fit alternatives not selected.'
        stages='PREP,W1_100,W2_100,W3_ANTIBMPNN,W4_ANTIBMPNN,W5_PANEL'
    elif fid.startswith('WORKFLOW'):
        dec='incorporated'; reason='Workflow graph and shared P0-P4 preparation adopted; distinct design hypotheses W1-W4 with one shared matched W5 evaluation.'
        stages='PREP,W1_1SHOT,W2_1SHOT,W3_ANTIBMPNN,W4_ANTIBMPNN,W5_PANEL'
    elif fid.startswith('BENCH'):
        dec='incorporated'; reason='E1-E4 completion contract and protocol separation adopted in frozen manifest; published predictor values retained as separate-scope context.'
        stages='W1_100,W2_100,W5_PANEL,PACKAGE'
    else:
        dec='incorporated'; reason='Preflight/review finding adopted with no-loss preservation and identity checks retained.'
        stages='PREP,W5_PANEL,PACKAGE'
    rc,msg=run(['decide','--finding-id',fid,'--decision',dec,'--reason',reason,'--stages',stages])
    if rc!=0: print('FAIL',fid,rc,msg[:200])
print('decisions done')
c=sqlite3.connect(ROOT+'/.execution/ledger.sqlite3')
for r in c.execute('select decision,count(*) n from findings group by decision'): print(r)
