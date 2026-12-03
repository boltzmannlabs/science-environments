import json, subprocess, sqlite3
ROOT='/home/boltzmann10/new_agent_scienece_env/antibody_design/task_015_il36r_igdesign_cdr_redesign/run_001_subagent_20261128T051639Z'
PHASE=ROOT+'/alternatives_20261128T170632Z'
LED='/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py'
c=sqlite3.connect(PHASE+'/.execution/ledger.sqlite3')
ids=[r[0] for r in c.execute('select id from findings')]
for fid in ids:
    if fid.startswith('bench'):
        dec='conflict_resolved'; reason='Score-direction audit: CE/NLL lower better; prior descending AntiBMPNN ranking is a scope label, not likelihood ranking. Prior ranking defect confined to report §5 prose; prior bytes untouched.'
        stages='DESIGN_A,PANEL_ALT,PACKAGE_ALT'
    elif fid.startswith('evidence'):
        dec='incorporated'; reason='Preflight corrections adopted: commit 70431eef is HEAD; ABB3 blocker scoped to ABB3 only; native self-zero scoring forbidden.'
        stages='ALT_PREP,DESIGN_B,EVAL_ABB3'
    elif fid.startswith('antigen'):
        dec='incorporated'; reason='Experimental reference = trimmed complex_hlr_6u6u.pdb; VH119/VL108 and mask map frozen; framework/VL/antigen protected.'
        stages='ALT_PREP,DESIGN_B,EVAL_ABB2,EVAL_ABB3'
    elif fid.startswith('scout'):
        dec='incorporated'; reason='Distinct design hypotheses A/B/C qualified; ABB2 executable, ABB3 blocked pending MAIN evaluator.'
        stages='DESIGN_A,DESIGN_B,DESIGN_C,EVAL_ABB2,EVAL_ABB3'
    else:
        dec='incorporated'; reason='Workflow graph adopted with 24+native ceiling, native-first evaluation, no oracle and no gate relaxation.'
        stages='DESIGN_A,DESIGN_B,DESIGN_C,EVAL_ABB2,EVAL_ABB3'
    r=subprocess.run(['python3',LED,'--root',PHASE,'decide','--finding-id',fid,'--decision',dec,'--reason',reason,'--stages',stages],capture_output=True,text=True)
    if r.returncode!=0: print('FAIL',fid,(r.stdout+r.stderr)[:150])
print('dispositions done',len(ids))
for row in c.execute('select decision,count(*) from findings group by decision'): print(row)
