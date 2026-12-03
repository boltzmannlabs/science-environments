from sci_tools import read_file
import json
ROOT='/home/boltzmann10/new_agent_scienece_env/antibody_design/task_015_il36r_igdesign_cdr_redesign/run_001_subagent_20261128T051639Z/research/'
for f in ['antigen_researcher_record.json','tool_scout_record.json','workflow_scientist_record.json','benchmark_analyst_record.json','evidence_reviewer_record.json']:
    d=json.loads(read_file(ROOT+f)['content'].split('|',1)[1] if False else open(ROOT+f).read())
    print('='*20, f, '='*20)
    print(json.dumps(d, indent=1)[:6000])
    print()
