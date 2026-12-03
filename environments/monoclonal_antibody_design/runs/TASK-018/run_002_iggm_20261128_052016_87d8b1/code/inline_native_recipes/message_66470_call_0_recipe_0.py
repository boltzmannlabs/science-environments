import json, pathlib
D=pathlib.Path('/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_13_18_20261128T051639Z/task18_subagent/research_records/run_001_subagent_20261128T051639Z')
for name in ['antigen_researcher','tool_scout','workflow_scientist','evidence_reviewer']:
    d=json.loads((D/f'{name}.json').read_text())
    print('='*30, name, 'status',d.get('status'),'run',d.get('native_run_id'))
    for f in d.get('findings',[]):
        print(' -',f.get('finding_id'),'|',f.get('severity'),'|',str(f.get('claim',''))[:220].replace('\n',' '))
    print('KEYS:',list(d.keys()))
