import json, pathlib, shutil, hashlib
base=pathlib.Path('/home/boltzmann10/new_agent_scienece_env/antibody_design')
run=base/'task_018_iggm_paired_cdr_sequence_structure_codesign/run_001_subagent_20261128T051639Z'
local=run/'research'
sres=base/'src/task_018_iggm_paired_cdr_sequence_structure_codesign/run_001_subagent_20261128T051639Z/research'
orig=pathlib.Path('/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_13_18_20261128T051639Z/task18_subagent/research_records/run_001_subagent_20261128T051639Z')
copied=[]
for f in local.glob('*_researcher.json'),:
    pass
files=list(local.glob('*.json'))
for f in files:
    if f.name in ('research_receipt.json','research_handoff.json'): continue
    d=json.loads(f.read_text())
    changed=False
    for art in d.get('artifacts',[]):
        p=pathlib.Path(art['path'])
        if not p.is_absolute() or not p.is_relative_to(run):
            # find basename in source locations
            cand=[sres/p.name, orig/p.name]
            src=next((c for c in cand if c.exists()),None)
            if src is None:
                print('MISSING',art['path']); continue
            dst=run/'research'/p.name
            if not dst.exists(): shutil.copy2(src,dst)
            art['path']='research/'+p.name
            # verify hash
            h=hashlib.sha256(dst.read_bytes()).hexdigest()
            if h!=art['sha256']: print('HASH MISMATCH',p.name,h[:10],art['sha256'][:10])
            changed=True
    if changed:
        f.write_text(json.dumps(d,indent=2)+'\n')
        copied.append(f.name)
print('rewritten records:',copied)
