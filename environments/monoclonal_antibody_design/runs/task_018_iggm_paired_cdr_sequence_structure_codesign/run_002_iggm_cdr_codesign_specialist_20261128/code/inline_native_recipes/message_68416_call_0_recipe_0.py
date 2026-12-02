import json, pathlib, hashlib, subprocess
run=pathlib.Path('/home/boltzmann10/new_agent_scienece_env/antibody_design/task_018_iggm_paired_cdr_sequence_structure_codesign/run_001_subagent_20261128T051639Z')
LED='/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py'
seeds=[20261128,20261129,20261130,20261131,20261132]
for wf in ['A','B']:
 for i,seed in enumerate(seeds,1):
    sid=f'{wf}_GEN_{i}_R2'; old=json.loads((run/'research'/f'stage_{sid}.json').read_text())
    new=dict(old); new['id']=f'{sid.replace("_R2","")}_M'
    new['kind']='manual'; new.pop('command',None); new.pop('resources',None)
    new['version']=old['version']+'+verified_existing_output_manual'
    pf=run/'research'/f'stage_{new["id"]}.json'; pf.write_text(json.dumps(new,indent=2)+'\n')
    r=subprocess.run(['python3',LED,'--root',str(run),'replace-stage','--stage',sid,'--file',str(pf),
      '--reason','Replace local retry planning with manual evidence registration of already-produced, verified IgGM output; identical scientific objective, endpoints, input hashes and output roles; no model re-execution.'],capture_output=True,text=True)
    print(sid,'->',new['id'],r.returncode,r.stdout.strip()[:130],r.stderr.strip()[:110])
