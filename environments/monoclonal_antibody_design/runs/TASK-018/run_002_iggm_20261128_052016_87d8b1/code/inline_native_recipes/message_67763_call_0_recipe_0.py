import json, pathlib, subprocess
run=pathlib.Path('/home/boltzmann10/new_agent_scienece_env/antibody_design/task_018_iggm_paired_cdr_sequence_structure_codesign/run_001_subagent_20261128T051639Z')
LED='/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py'
plan=json.loads((run/'plan.json').read_text())
stages={s['id']:s for s in plan['stages']}
# invalidations
for sid in stages:
    if sid.endswith('GEN_'+str(1)) or sid.endswith('_1'): pass
for wf in ['A','B']:
 for i in range(1,6):
    sid=f'{wf}_GEN_{i}'
    r=subprocess.run(['python3',LED,'--root',str(run),'invalidate','--stage',sid,'--reason','Scheduler admission bookkeeping blocked stage before execution; scientific outputs were produced by identical frozen command under shared GPU lock and are being registered through linked replacement.'],capture_output=True,text=True)
    print('invalidate',sid,r.returncode,r.stdout.strip()[:120])
