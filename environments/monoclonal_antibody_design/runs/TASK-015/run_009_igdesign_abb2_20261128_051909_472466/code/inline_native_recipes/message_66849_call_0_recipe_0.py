import json, subprocess, sqlite3
ROOT='/home/boltzmann10/new_agent_scienece_env/antibody_design/task_015_il36r_igdesign_cdr_redesign/run_001_subagent_20261128T051639Z'
LED='/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py'
def run(a):
    r=subprocess.run(['python3',LED,'--root',ROOT]+a,capture_output=True,text=True)
    return r.returncode,(r.stdout+r.stderr).strip()
c=sqlite3.connect(ROOT+'/.execution/ledger.sqlite3'); c.row_factory=sqlite3.Row
rows=[dict(r) for r in c.execute('select finding_id,claim,worker,status from findings order by rowid')]
print('findings in ledger:',len(rows))
# Decision policy: default incorporate into relevant stages; grant blocker resolved (boltzmann live in MAIN); 
# CSV overstatement closed as conflict_resolved; hash-drift warning incorporated as provenance.
for r in rows:
    fid=r['finding_id']; claim=r['claim']
    if fid=='REVIEW-R03':
        dec='conflict_resolved'; reason='Verified by independent recount: HCDR1 native in all HCDR3-scope rows (121) but varied in 56 HCDR123 rows; report.md must state corrected scope. Does not affect frozen positional masks.'
        stages='PREP,PACKAGE'
    elif fid=='REVIEW-R02':
        dec='conflict_resolved'; reason='Independently recomputed on-disk digests confirmed; stale native-write envelope hashes replaced by verified byte identities. No scientific content drift.'
        stages='PREP'
    elif fid=='SCOUT-R01':
        dec='conflict_resolved'; reason='Boltzmann submit/status/upload/download confirmed live in MAIN session 20261128_051909_472466; boltzmann:tools contract loaded. Scout grant gap was session-scoped, not MAIN limitation. W3/W4/W5 eligible.'
        stages='W3_ANTIBMPNN,W4_ANTIBMPNN,W5_PANEL'
    elif fid.startswith('ANTIGEN'):
        dec='incorporated'; reason='Antigen identity/VH-VL/CDR/construct evidence adopted; positional masks and native pair frozen in stage manifest.'
        stages='PREP,W1_1SHOT,W2_1SHOT,W5_PANEL'
    elif fid.startswith('SCOUT'):
        dec='incorporated'; reason='Tool shortlist adopted: verified local IgDesign primary, AntiBMPNN/Boltz2 platform for matched endpoints; alternatives lower task-fit.'
        stages='PREP,W1_100,W2_100,W3_ANTIBMPNN,W4_ANTIBMPNN,W5_PANEL'
    elif fid.startswith('WORKFLOW'):
        dec='incorporated'; reason='Workflow graph and shared preparation P0-P4 adopted; distinct design hypotheses W1-W4 plus shared matched W5 evaluation.'
        stages='PREP,W1_1SHOT,W2_1SHOT,W3_ANTIBMPNN,W4_ANTIBMPNN,W5_PANEL'
    elif fid.startswith('BENCH'):
        dec='incorporated'; reason='E1-E4 completion contract and protocol-separation rules adopted in frozen stage manifest; published predictor values kept as separate-scope context.'
        stages='W1_100,W2_100,W5_PANEL,PACKAGE'
    elif fid.startswith('REVIEW'):
        dec='incorporated'; reason='Preflight review findings adopted; no-loss finding preservation and identity checks retained.'
        stages='PREP,W5_PANEL,PACKAGE'
    else:
        dec='incorporated'; reason='Research finding adopted into frozen plan.'
        stages='PREP'
    rc,msg=run(['decide','--finding-id',fid,'--decision',dec,'--reason',reason,'--stages',stages])
    if rc!=0: print('FAIL',fid,rc,msg[:200])
print('decisions applied')
for r in c.execute('select decision,count(*) n from findings group by decision'): print(dict(r))
