import json, pathlib, hashlib
base=pathlib.Path('/home/boltzmann10/new_agent_scienece_env/antibody_design')
run=base/'task_018_iggm_paired_cdr_sequence_structure_codesign/run_001_subagent_20261128T051639Z'
plan=json.loads((run/'plan.json').read_text())
def sha(p): return hashlib.sha256(pathlib.Path(p).read_bytes()).hexdigest()
init=run/'inputs/wfB_init_frame_only/8tbq_sns101_allcdr_design.pdb'
for s in plan['stages']:
    for a in s['inputs']:
        if a.get('from_stage'): continue
        p=pathlib.Path(a['path'])
        if p.is_file() and not a.get('sha256'):
            a['sha256']=sha(p)
        elif p.is_dir():
            a['path']=str(init); a['sha256']=sha(init); a['role']='framework_only_init_file'
(run/'plan.json').write_text(json.dumps(plan,indent=2)+'\n')
print('done',sum(1 for s in plan['stages'] for a in s['inputs'] if not a.get('from_stage') and not a.get('sha256')),'missing')
