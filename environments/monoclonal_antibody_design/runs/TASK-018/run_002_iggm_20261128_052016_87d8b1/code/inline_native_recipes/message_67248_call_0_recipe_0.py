import json, pathlib, subprocess, time
run=pathlib.Path('/home/boltzmann10/new_agent_scienece_env/antibody_design/task_018_iggm_paired_cdr_sequence_structure_codesign/run_001_subagent_20261128T051639Z')
plan=json.loads((run/'plan.json').read_text())
stages={s['id']:s for s in plan['stages']}
for i in range(1,6):
    sid=f'A_GEN_{i}'; s=stages[sid]
    out=pathlib.Path(s['outputs'][0]['path']); out.mkdir(parents=True,exist_ok=True)
    cmd=s['command']
    # replace output dir with the original one (already same)
    log=out/'execution.log'
    t0=time.time()
    with log.open('a') as fh:
        fh.write(f'START {time.strftime("%FT%TZ",time.gmtime())} stage={sid}\n')
        r=subprocess.run(cmd,cwd=s['cwd'],stdout=fh,stderr=subprocess.STDOUT)
        fh.write(f'END rc={r.returncode} elapsed={time.time()-t0:.1f}s\n')
    files=sorted(out.glob('*'))
    print(sid,'rc',r.returncode,'elapsed',round(time.time()-t0,1),'files',[f.name for f in files][:8])
