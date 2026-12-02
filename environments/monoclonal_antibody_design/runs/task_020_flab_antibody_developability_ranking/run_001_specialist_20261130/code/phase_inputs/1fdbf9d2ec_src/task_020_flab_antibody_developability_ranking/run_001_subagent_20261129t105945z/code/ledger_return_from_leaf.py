#!/usr/bin/env python3
"""Write one canonical consolidated v2.0 research return for ledger import."""
import json, hashlib, os
run='/home/boltzmann10/new_agent_scienece_env/antibody_design/task_020_flab_antibody_developability_ranking/run_001_subagent_20261129T105945Z'
def sha(p): return hashlib.sha256(open(p,'rb').read()).hexdigest()
d=json.load(open(run+'/research/workflow_scientist_leaf.json'))
findings=d['findings']
for f in findings:
    f.setdefault('finding_id','workflow.'+str(findings.index(f)))
    f.setdefault('owner','antibody-workflow-scientist-v2')
    f.setdefault('affected_stages',['SCORE_G1','SCORE_G2'])
payload={
 'schema_version':'2.0','task_id':'task_020_flab_antibody_developability_ranking',
 'run_id':'run_001_subagent_20261129T105945Z','phase':'research',
 'worker':'antibody-workflow-scientist-v2','status':'completed','scientific_execution_performed':False,
 'native_run_id':'sa-0-d39c963d','parent_native_run_id':'sa-0-4d3bf3c8',
 'findings':findings,
 'artifacts':[{'path':run+'/research/workflow_scientist_leaf.json','sha256':sha(run+'/research/workflow_scientist_leaf.json')},
              {'path':run+'/research/antigen_researcher_leaf.json','sha256':sha(run+'/research/antigen_researcher_leaf.json')},
              {'path':run+'/research/tool_scout_leaf.json','sha256':sha(run+'/research/tool_scout_leaf.json')}],
 'blockers':d.get('blockers',[]),
 'next_action':'MAIN repaired pinned adapter, downloaded weights, froze method and launched full-panel scoring.',
 'child_returns':[{'worker':'antigen-researcher-v2','native_run_id':'sa-0-f09f1244','status':'completed','record_path':run+'/research/antigen_researcher_leaf.json','sha256':sha(run+'/research/antigen_researcher_leaf.json')},
                  {'worker':'antibody-tool-scout-v2','native_run_id':'sa-1-209d1626','status':'completed','record_path':run+'/research/tool_scout_leaf.json','sha256':sha(run+'/research/tool_scout_leaf.json')}]
}
p=run+'/research/ledger_return_workflow.json'
json.dump(payload,open(p,'w'),indent=2)
print(p,sha(p))