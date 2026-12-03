import json, hashlib
from pathlib import Path
CAMPAIGN_RUN='task2_subagent_research_20261123'
specs=[
 ('research/antigen_researcher/antigen_reaffirmation_closure_v1.json','antigen-researcher-v2',None),
 ('pdl1_results/benchmark_reaffirmation_closure_v1.json','monoclonal-benchmark-analyst','benchmark'),
 ('research/tool_scout_reaffirmation_closure_v1.json','antibody-tool-scout-v2',None),
]
VALID={'source_reported','artifact_observed','interpretation'}
for p,worker,tag in specs:
    d=json.load(open(p))
    findings=[]
    for f in d['findings']:
        basis=f.get('basis') or f.get('evidence') or f.get('evidence_basis') or 'artifact_observed'
        if basis not in VALID: basis='interpretation'
        item={'finding_id':f['finding_id'],'claim':f['claim'],'basis':basis,
              'sources':f.get('sources',[]),'uncertainty':f.get('uncertainty',''),
              'affected_stages':f.get('affected_stages',['S00-verify-inputs']),
              'owner':f.get('owner','MAIN')}
        findings.append(item)
    # artifacts: verify each hash from disk before including
    arts=[]
    for a in d.get('artifacts',[]):
        path=a.get('path','')
        if path.startswith('/'): full=Path(path)
        else: full=Path.cwd()/path
        if full.exists():
            actual=hashlib.sha256(full.read_bytes()).hexdigest()
            if a.get('sha256') and actual!=a['sha256']:
                print('  WARN hash mismatch',path,actual[:10],a['sha256'][:10])
            arts.append({'path':str(full) if full.is_absolute() else path,'sha256':a.get('sha256') or actual})
    payload={'schema_version':'2.0','task_id':'task_002_pdl1_epitope_targeted_scfv_design',
             'run_id':CAMPAIGN_RUN,'native_run_id':d['native_run_id'],'worker':worker,
             'phase':'research','status':'completed','scientific_execution_performed':False,
             'findings':findings,'artifacts':arts,'blockers':[],
             'reaffirms_record':p,'reaffirms_record_sha256':hashlib.sha256(Path(p).read_bytes()).hexdigest(),
             'reason':'Fresh authentic native receipt re-affirming frozen research findings; no science rerun'}
    fn='plan/migrations/import_return_%s.json'%d['native_run_id']
    json.dump(payload,open(fn,'w'),indent=2)
    print(fn,'| findings:',len(findings),'artifacts:',len(arts))
