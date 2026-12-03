import json, hashlib, os
R='/home/boltzmann10/new_agent_scienece_env/antibody_design/task_011_il17a_igdesign_cdr_redesign'
D=R+'/research/returns'
files=['antigen-researcher-v2.json','antibody-tool-scout-v2.json','antibody-workflow-scientist-v2.json','monoclonal-benchmark-analyst.json','evidence_review_task011.json']
for f in files:
    p=D+'/'+f
    d=json.load(open(p))
    h=hashlib.sha256(open(p,'rb').read()).hexdigest()
    print(f,'| sha',h[:12],'| worker',d.get('worker'),'| phase',d.get('phase'),'| status',d.get('status'),'| run',d.get('run_id'),'| native',d.get('native_run_id'),'| findings',len(d.get('findings',[])))
    print('   verdict:',d.get('verdict'),'| unresolved:',d.get('unresolved_required'),'| results_sha:',str(d.get('results_sha256'))[:16])
