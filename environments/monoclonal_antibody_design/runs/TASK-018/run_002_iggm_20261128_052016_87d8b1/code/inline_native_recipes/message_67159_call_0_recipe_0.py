import json, pathlib, hashlib, shutil
base=pathlib.Path('/home/boltzmann10/new_agent_scienece_env/antibody_design')
run=base/'task_018_iggm_paired_cdr_sequence_structure_codesign/run_001_subagent_20261128T051639Z'
src=base/'src/task_018_iggm_paired_cdr_sequence_structure_codesign/run_001_subagent_20261128T051639Z'
plan=json.loads((run/'plan.json').read_text())
# move inputs & code into task root (as execution workspace), keep src copies as source records
for rel in ['inputs','code']:
    dst=run/rel
    if not dst.exists(): shutil.copytree(src/rel,dst)
# rewrite paths: src inputs -> run inputs; any existing raw/scoring stays in run
def fix(o):
    if isinstance(o,dict):
        return {k:fix(v) for k,v in o.items()}
    if isinstance(o,list): return [fix(x) for x in o]
    if isinstance(o,str): return o.replace(str(src),str(run))
    return o
plan=fix(plan)
(run/'plan.json').write_text(json.dumps(plan,indent=2)+'\n')
print('plan rewritten; stage0 input',plan['stages'][0]['inputs'][0]['path'])
