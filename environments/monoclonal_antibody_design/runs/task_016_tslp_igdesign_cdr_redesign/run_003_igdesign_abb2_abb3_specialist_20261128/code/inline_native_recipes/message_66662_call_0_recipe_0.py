import json
RUN='/home/boltzmann10/new_agent_scienece_env/antibody_design/task_016_tslp_igdesign_cdr_redesign/run_001_subagent_20261128T051639Z'
for name in ['antigen-researcher-v2','antibody-tool-scout-v2','monoclonal-benchmark-analyst','antibody-workflow-scientist-v2','monoclonal-evidence-reviewer-v2']:
    d=json.load(open(f'{RUN}/research/{name}.json'))
    print('\n=========',name,'=========')
    print('top keys:', list(d.keys()))
    print('schema:', d.get('schema_version'),'phase:',d.get('phase'),'native_run_id:',d.get('native_run_id'),'artifacts:',d.get('artifacts'))
    fs=d.get('findings',[])
    print('n_findings:', len(fs))
    for f in fs:
        print('  -', f.get('finding_id'),'|',f.get('claim','')[:180])
