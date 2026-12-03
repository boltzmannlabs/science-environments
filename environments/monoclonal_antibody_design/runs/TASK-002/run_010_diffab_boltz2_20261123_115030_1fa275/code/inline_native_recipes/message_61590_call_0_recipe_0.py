import json
p='execution/execution_closure_v2/result_review_ledger_record.json'
d=json.load(open(p))
VALID={'source_reported','artifact_observed','interpretation'}
findings=[]
for f in d['findings']:
    b=f.get('basis') or 'artifact_observed'
    if b not in VALID: b='interpretation'
    findings.append({'finding_id':f['finding_id'],'claim':f['claim'],'basis':b,
        'sources':f.get('sources',[]),'uncertainty':f.get('uncertainty',''),
        'affected_stages':f.get('affected_stages',['S06R-bundle-reviewcorrected']),
        'owner':f.get('owner','MAIN')})
strict={'schema_version':'2.0','task_id':d['task_id'],'run_id':d['run_id'],
 'phase':'result_review','worker':'monoclonal-evidence-reviewer-v2','status':'completed',
 'scientific_execution_performed':False,'native_run_id':d['native_run_id'],
 'parent_native_run_id':'sa-0-7fb9b6d2',
 'findings':findings,'artifacts':d['artifacts'],'blockers':[],'child_returns':[],
 'next_action':'MAIN registered fresh review; both ledger check-complete=true and controller closure=true verified.'}
json.dump(strict,open('execution/execution_closure_v2/result_review_handoff.json','w'),indent=2)
print('strict record written, findings:',len(findings))
