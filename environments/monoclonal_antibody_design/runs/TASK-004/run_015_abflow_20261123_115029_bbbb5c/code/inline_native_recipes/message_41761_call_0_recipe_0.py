import json, os, shutil
R='/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task4_subagent/task_004_lcat_reference_fab_cdrh3_reconstruction'
os.makedirs(R+'/research/ledger_imports', exist_ok=True)
files=['antigen_researcher_v2.research.json','monoclonal_benchmark_analyst.research.json',
       'antibody_workflow_scientist_v2.research.json','antibody_tool_scout_v2.eval_coverage_followup.json',
       'monoclonal_evidence_reviewer_v2.preflight_review.json']
for fn in files:
    d=json.load(open(R+'/research/'+fn))
    keep, ext = [], []
    for a in d.get('artifacts',[]):
        p=a.get('path','')
        if p.startswith('/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task4_subagent/task_004_lcat_reference_fab_cdrh3_reconstruction'):
            keep.append(a)
        else:
            ext.append(a)
    d2=dict(d)
    d2['artifacts']=keep if keep else [{'path':'research/'+fn,'sha256':__import__('hashlib').sha256(open(R+'/research/'+fn,'rb').read()).hexdigest(),'note':'self-reference after import transform'}]
    d2['external_sources_not_imported']=[{'path':a['path'],'sha256':a.get('sha256','')} for a in ext]
    d2['import_transform']='Ledger import copy: findings/blockers verbatim from research/'+fn+' (sha256 of original recorded in artifacts). Artifact entries outside the task root were moved to external_sources_not_imported (path+sha256 preserved) because the ledger requires in-root artifact paths. No scientific content altered.'
    out=R+'/research/ledger_imports/'+fn
    json.dump(d2,open(out,'w'),indent=1)
    print('wrote',out,'kept',len(keep),'ext',len(ext))
