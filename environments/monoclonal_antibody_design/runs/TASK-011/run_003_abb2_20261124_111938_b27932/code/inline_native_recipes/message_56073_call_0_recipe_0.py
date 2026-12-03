import json, glob, os
# Search all task-owned and campaign dirs for any monoclonal-evidence-reviewer-v2 return with research/preflight phase
roots=[
 '/home/boltzmann10/new_agent_scienece_env/antibody_design/task_011_il17a_igdesign_cdr_redesign',
 '/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_6_12_20261124T111609Z/task11_subagent',
]
found=[]
for root in roots:
    for p in glob.glob(root+'/**/*.json',recursive=True):
        try: d=json.load(open(p))
        except Exception: continue
        if isinstance(d,dict) and d.get('worker')=='monoclonal-evidence-reviewer-v2' and d.get('phase') in ('research','preflight_review'):
            found.append((p,d.get('phase'),d.get('run_id'),d.get('native_run_id')))
print('found research/preflight returns:',len(found))
for x in found[:20]: print(' ',x)
