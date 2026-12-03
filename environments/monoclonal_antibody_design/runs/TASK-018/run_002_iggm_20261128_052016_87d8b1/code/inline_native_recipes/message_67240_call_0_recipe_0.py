import json, subprocess, pathlib
run=pathlib.Path('/home/boltzmann10/new_agent_scienece_env/antibody_design/task_018_iggm_paired_cdr_sequence_structure_codesign/run_001_subagent_20261128T051639Z')
plan=json.loads((run/'plan.json').read_text()); led='/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py'
for sf in sorted(run.glob('stage_*_R.json')):
    new=json.loads(sf.read_text()); old_id=new['id'][:-2]
    old=next(s for s in plan['stages'] if s['id']==old_id)
    new['outputs']=[{'path':str(run/'raw'/'run_v2'/pathlib.Path(old['outputs'][0]['path']).name),'role':'generation_directory'}]
    new['command']=[str(run/'raw'/'run_v2'/pathlib.Path(old['outputs'][0]['path']).name) if a==old['outputs'][0]['path'] else a for a in new['command']]
    sf.write_text(json.dumps(new,indent=2)+'\n')
    rep=subprocess.run(['python3',led,'--root',str(run),'replace-stage','--stage',old_id,'--file',str(sf),
      '--reason','Explicit gpu_mb=4096 for scheduler admission; same tool/command/params/endpoints; output path only versioned to avoid collision.'],capture_output=True,text=True)
    print(new['id'],rep.returncode,rep.stdout.strip()[:180],rep.stderr.strip()[:120])
