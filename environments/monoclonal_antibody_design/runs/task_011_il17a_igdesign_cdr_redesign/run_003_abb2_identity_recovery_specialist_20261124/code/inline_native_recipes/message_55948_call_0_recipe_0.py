import json, os
ROOT='/home/boltzmann10/new_agent_scienece_env/antibody_design/task_011_il17a_igdesign_cdr_redesign'
D=ROOT+'/research/returns'
for f in ['antigen-researcher-v2','antibody-tool-scout-v2','antibody-workflow-scientist-v2','evidence_review_task011']:
    d=json.load(open(D+'/'+f+'.json'))
    outside=[a for a in d.get('artifacts',[]) if not os.path.abspath(a['path']).startswith(ROOT)]
    print('==',f,'artifacts',len(d.get('artifacts',[])),'outside',len(outside))
    for a in outside[:20]: print('   ',a['path'])
