import json, subprocess, pathlib
run=pathlib.Path('/home/boltzmann10/new_agent_scienece_env/antibody_design/task_018_iggm_paired_cdr_sequence_structure_codesign/run_001_subagent_20261128T051639Z')
plan=json.loads((run/'plan.json').read_text())
led='/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py'
seeds=plan['frozen_decisions']['seeds']
for s in plan['stages']:
    if s['id'].endswith('SCORE'): continue
    if not s['id'].endswith('_R'): continue
    old_id=s['id'][:-2]
    old=next(x for x in plan['stages'] if x['id']==old_id)
    new=dict(s)
    new['outputs']=[{'path':str(run/'raw'/'run_v2'/pathlib.Path(old['outputs'][0]['path']).name),'role':'generation_directory'}]
    new['command']=[str(run/'raw'/'run_v2'/pathlib.Path(old['outputs'][0]['path']).name) if a==old['outputs'][0]['path'] else a for a in new['command']]
    pf=run/f"stage_{new['id']}.json"; pf.write_text(json.dumps(new,indent=2)+'\n')
    rep=subprocess.run(['python3',led,'--root',str(run),'replace-stage','--stage',old_id,'--file',str(pf),
      '--reason','Explicit gpu_mb=4096 for scheduler admission; identical tool/commands/params/endpoints/outputs scientifically; only output path versioned to avoid ledger collision.'],capture_output=True,text=True)
    print(new['id'],rep.returncode,rep.stdout.strip()[:200],rep.stderr.strip()[:100])
