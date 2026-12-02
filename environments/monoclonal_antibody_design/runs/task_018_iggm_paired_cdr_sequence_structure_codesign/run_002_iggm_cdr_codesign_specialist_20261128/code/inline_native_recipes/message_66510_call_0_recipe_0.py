import json, pathlib, hashlib, subprocess
base=pathlib.Path('/home/boltzmann10/new_agent_scienece_env/antibody_design')
run=base/'task_018_iggm_paired_cdr_sequence_structure_codesign/run_001_subagent_20261128T051639Z'
sres=base/'src/task_018_iggm_paired_cdr_sequence_structure_codesign/run_001_subagent_20261128T051639Z/research'
names={'antigen-researcher-v2':'antigen_researcher.json','antibody-tool-scout-v2':'tool_scout.json',
 'monoclonal-benchmark-analyst':'benchmark_analyst.json','antibody-workflow-scientist-v2':'workflow_scientist.json',
 'monoclonal-evidence-reviewer-v2':'evidence_reviewer.json'}
child=[{'worker':w,'phase':'research','status':'returned','artifact':str(sres/f),
      'sha256':hashlib.sha256((sres/f).read_bytes()).hexdigest()} for w,f in names.items()]
receipt={'child_returns':child,'parent_findings':[],'artifacts':[],'blockers':[]}
(run/'research_receipt.json').write_text(json.dumps(receipt,indent=2)+'\n')
cmd=['/home/boltzmann10/anaconda3/bin/python','/home/boltzmann10/.sci/skills/monoclonal-research-handoffs/scripts/assemble_handoff.py',
 '--task-root',str(run),'--task-id','task_018_iggm_paired_cdr_sequence_structure_codesign',
 '--run-id','run_001_subagent_20261128T051639Z','--phase','research','--worker','antibody-specialist-v2',
 '--receipt-file',str(run/'research_receipt.json'),'--output',str(run/'research_handoff.json')]
r=subprocess.run(cmd,capture_output=True,text=True); print('rc',r.returncode); print(r.stdout[:4000]); print(r.stderr[:2000])
