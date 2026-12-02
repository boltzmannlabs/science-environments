import json, pathlib, shutil, hashlib
src=pathlib.Path('/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_13_18_20261128T051639Z/task18_subagent/research_records/run_001_subagent_20261128T051639Z')
run=pathlib.Path('/home/boltzmann10/new_agent_scienece_env/antibody_design/task_018_iggm_paired_cdr_sequence_structure_codesign/run_001_subagent_20261128T051639Z')
res=run/'research'
keep=['antigen_researcher.json','tool_scout.json','benchmark_analyst.json','workflow_scientist.json','evidence_reviewer.json',
 'computed_cdr_epitope.txt','protocol_8tbq_endpoints.json','pdbx_8tbq.cif','rcsb_8tbq.pdb','iggm_iclr2025.pdf','evidence_reviewer_response.json']+[p.name for p in src.glob('rcsb_8tbq_*.json')]
for f in keep:
    s=src/f
    if s.exists(): shutil.copy2(s,res/f)
print('copied',len(list(res.glob('*'))))
# Build receipt file with child_returns pointing to copied files
names={'antigen-researcher-v2':'antigen_researcher.json','antibody-tool-scout-v2':'tool_scout.json',
 'monoclonal-benchmark-analyst':'benchmark_analyst.json','antibody-workflow-scientist-v2':'workflow_scientist.json',
 'monoclonal-evidence-reviewer-v2':'evidence_reviewer.json'}
child=[]
for w,f in names.items():
    child.append({'worker':w,'phase':'research','status':'returned','artifact':str(res/f),
      'sha256':hashlib.sha256((res/f).read_bytes()).hexdigest()})
receipt={'child_returns':child,'parent_findings':[],'artifacts':[],'blockers':[]}
rp=res/'research_receipt.json'; rp.write_text(json.dumps(receipt,indent=2)+'\n')
print('receipt ready')
