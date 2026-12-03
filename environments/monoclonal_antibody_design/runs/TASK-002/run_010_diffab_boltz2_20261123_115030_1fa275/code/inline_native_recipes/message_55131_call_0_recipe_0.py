import json,hashlib
src=json.load(open('reviews/run_004/result_review_task2_run004.json'))
basis_map={'artifact_observed':'artifact_observed','source_reported':'source_reported','interpretation':'interpretation'}
findings=[]
for f in src['findings']:
    eb=f.get('evidence_basis','artifact_observed')
    b=next((v for k,v in basis_map.items() if eb.startswith(k)),'artifact_observed')
    item={'finding_id':f['finding_id'],'claim':f['claim'],'basis':b,
          'sources':f.get('sources',[]),'uncertainty':f.get('uncertainty',''),
          'affected_stages':f.get('affected_stages',['S06R-bundle-reviewcorrected']),
          'owner':f.get('owner','MAIN')}
    findings.append(item)
rec={'schema_version':'2.0',
 'task_id':'task_002_pdl1_epitope_targeted_scfv_design',
 'run_id':'run_004_diffab_codesign_local',
 'phase':'result_review',
 'worker':'monoclonal-evidence-reviewer-v2',
 'status':'completed',
 'scientific_execution_performed':False,
 'native_run_id':src['leaf_reviewer_run_id'],
 'parent_native_run_id':'sa-0-6fd96708',
 'findings':findings,
 'artifacts':[{'path':'reviews/run_004/result_review_task2_run004.json',
    'sha256':'db1065e78a040d23fe326e86286b278fa5689e2aae90680d8a5fe5471e3fe566'}],
 'blockers':[],
 'child_returns':[],
 'next_action':'MAIN: rv-10 corrected additively (stale H5 digest replaced in execution/S06R/evidence.json, original archived as .pre_rv10_correction); rv-04 retained as disclosed accepted note; no science rerun, no state.db edits.'}
json.dump(rec,open('reviews/run_004/result_review_handoff.json','w'),indent=2)
print('handoff record written with',len(findings),'findings')
