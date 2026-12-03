import json
p='/home/boltzmann10/new_agent_scienece_env/antibody_design/task_017_tnfrsf9_igdesign_cdr_redesign/run_001_subagent_20261128T051639Z/research/plan.json'
d=json.load(open(p))
for s in d['stages']:
    print(s['id'],'deps=',s['depends_on'])
    for a in s['inputs']:
        if a.get('from_stage'): print('   ',a['path'],'from',a['from_stage'],'OK' if a['from_stage'] in s['depends_on'] else 'MISSING')
