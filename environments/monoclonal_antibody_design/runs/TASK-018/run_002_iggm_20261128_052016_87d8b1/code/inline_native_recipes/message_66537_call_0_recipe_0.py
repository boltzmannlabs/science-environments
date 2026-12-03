import json, pathlib, hashlib
base=pathlib.Path('/home/boltzmann10/new_agent_scienece_env/antibody_design')
run=base/'task_018_iggm_paired_cdr_sequence_structure_codesign/run_001_subagent_20261128T051639Z'
sres=base/'src/task_018_iggm_paired_cdr_sequence_structure_codesign/run_001_subagent_20261128T051639Z/research'
# copy records under task root as well so scoped() works
local=run/'research'; local.mkdir(exist_ok=True)
names={'antigen-researcher-v2':('antigen_researcher.json','sa-0-4d58268f','completed'),
 'antibody-tool-scout-v2':('tool_scout.json','sa-1-8b2979e7','blocked'),
 'monoclonal-benchmark-analyst':('benchmark_analyst.json','sa-2-0882b82e','completed'),
 'antibody-workflow-scientist-v2':('workflow_scientist.json','sa-0-a98736d7','completed'),
 'monoclonal-evidence-reviewer-v2':('evidence_reviewer.json','sa-0-73098da8','completed')}
child=[]
for w,(f,nid,st) in names.items():
    data=json.loads((sres/f).read_text())
    assert data['worker']==w and data['status']==st, (w,data['worker'],data['status'])
    assert data.get('native_run_id')==nid, (w,data.get('native_run_id'),nid)
    rel='research/'+f
    import shutil
    if not (local/f).exists(): shutil.copy2(sres/f,local/f)
    child.append({'worker':w,'native_run_id':nid,'status':st,'record_path':rel,
      'sha256':hashlib.sha256((local/f).read_bytes()).hexdigest()})
receipt={'child_returns':child,'native_run_id':'sa-0-d94a3c2f','parent_native_run_id':'sa-0-57f8f72d',
 'next_action':'MAIN reconciles native receipts, accounts for every finding and advances ready stages.'}
(run/'research_receipt.json').write_text(json.dumps(receipt,indent=2)+'\n')
print('receipt rebuilt')
