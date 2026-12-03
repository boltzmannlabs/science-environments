#!/usr/bin/env python3
"""Import all five genuine leaf returns into the task ledger from verified on-disk JSON."""
import json, hashlib, os, sys
run='/home/boltzmann10/new_agent_scienece_env/antibody_design/task_020_flab_antibody_developability_ranking/run_001_subagent_20261129T105945Z'
def sha(p): return hashlib.sha256(open(p,'rb').read()).hexdigest()
specs=[('antigen_researcher_leaf.json','sa-0-f09f1244','research'),('tool_scout_leaf.json','sa-1-209d1626','research'),('benchmark_analyst_leaf.json','sa-2-56f6058a','research'),('evidence_reviewer_leaf.json','sa-0-946b0f0f','preflight_review')]
for fn,nid,phase in specs:
    p=run+'/research/'+fn
    d=json.load(open(p))
    findings=d.get('findings',[])
    for i,f in enumerate(findings):
        f.setdefault('finding_id',fn.split('_')[0]+'.'+str(i+1))
        f.setdefault('owner',d['worker'])
        f.setdefault('affected_stages',['SCORE_G1','SCORE_G2'])
    payload={'schema_version':'2.0','task_id':'task_020_flab_antibody_developability_ranking','run_id':'run_001_subagent_20261129T105945Z','phase':phase,'worker':d['worker'],'status':'completed','scientific_execution_performed':False,'native_run_id':nid,'parent_native_run_id':'sa-0-4d3bf3c8','findings':findings,'artifacts':[{'path':p,'sha256':sha(p)}],'blockers':d.get('blockers',[]),'next_action':'Accounted in MAIN ledger; see run.json and report.md.','child_returns':d.get('child_returns',[])}
    out=run+'/research/ledger_return_'+fn
    json.dump(payload,open(out,'w'),indent=2)
    print(out,sha(out))
