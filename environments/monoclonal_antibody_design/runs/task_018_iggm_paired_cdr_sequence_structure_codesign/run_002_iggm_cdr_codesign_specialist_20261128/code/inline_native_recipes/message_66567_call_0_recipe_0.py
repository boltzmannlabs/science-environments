import json, pathlib, shutil, hashlib
base=pathlib.Path('/home/boltzmann10/new_agent_scienece_env/antibody_design')
run=base/'task_018_iggm_paired_cdr_sequence_structure_codesign/run_001_subagent_20261128T051639Z'
local=run/'research'
sres=base/'src/task_018_iggm_paired_cdr_sequence_structure_codesign/run_001_subagent_20261128T051639Z/research'
orig=pathlib.Path('/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_13_18_20261128T051639Z/task18_subagent/research_records/run_001_subagent_20261128T051639Z')
names={'antigen_researcher.json','tool_scout.json','benchmark_analyst.json','workflow_scientist.json','evidence_reviewer.json'}
# Restore original leaf bytes from source (my earlier rewrite changed them); then remap artifacts into task root.
for f in names:
    src=sres/f  # pristine copies copied earlier
    d=json.loads(src.read_text())
    for art in d.get('artifacts',[]):
        p=pathlib.Path(art['path'])
        if p.is_absolute() and p.is_relative_to(run): continue
        # find file by basename across known dirs
        cand=[orig/p.name, sres/p.name, p]
        found=next((c for c in cand if c.is_file()),None)
        if found is None:
            print('UNRESOLVED',f,p.name); continue
        dst=local/('artifact_'+p.name)
        if not dst.exists(): shutil.copy2(found,dst)
        h=hashlib.sha256(dst.read_bytes()).hexdigest()
        if h!=art['sha256']: print('HASHMISMATCH',f,p.name,h[:12],art['sha256'][:12])
        art['path']='research/artifact_'+p.name
    (local/f).write_text(json.dumps(d,indent=2)+'\n')
print('done; local files:',len(list(local.glob('*'))))
