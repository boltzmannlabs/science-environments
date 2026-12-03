import json, subprocess
run='/home/boltzmann10/new_agent_scienece_env/antibody_design/task_018_iggm_paired_cdr_sequence_structure_codesign/run_001_subagent_20261128T051639Z'
plan=json.load(open(run+'/plan.json'))
led='/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py'
for s in plan['stages']:
    if s['id'].endswith('SCORE'): continue
    # resource-corrected replacement with a new stage ID, blocking the original first
    blk=subprocess.run(['python3',led,'--root',run,'block','--stage',s['id'],'--reason','Scheduler requires explicit gpu_mb; original stage retains frozen scientific settings, replaced by resource-annotated equivalent.'],capture_output=True,text=True)
    new=dict(s); new['id']=s['id']+'_R'
    new['resources']={**s['resources'],'gpu_mb':4096}
    pf=run+'/stage_'+new['id']+'.json'
    open(pf,'w').write(json.dumps(new,indent=2)+'\n')
    rep=subprocess.run(['python3',led,'--root',run,'replace-stage','--stage',s['id'],'--file',pf,'--reason','Explicit gpu_mb=4096 for scheduler admission; identical tool/commands/params/endpoints/outputs; scientific settings unchanged.'],capture_output=True,text=True)
    print(s['id'],'->',new['id'],'block',blk.returncode,'replace',rep.returncode,rep.stdout.strip()[:150],rep.stderr.strip()[:150])
