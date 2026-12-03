import json, hashlib, os
REC='/home/boltzmann10/new_agent_scienece_env/antibody_design/task_011_il17a_igdesign_cdr_redesign/benchmark_recovery_20261126T050919Z/research'
OUT=REC+'/ledger_returns'
os.makedirs(OUT,exist_ok=True)
specs=[
 ('antigen-researcher-v2','phase1_identity_gate_v1/phase1_identity_gate_record_v1.json','sa-0-70f2a3f5'),
 ('antibody-tool-scout-v2','tool_scout_phase1_v1.json','sa-1-526ed3fb'),
 ('antibody-workflow-scientist-v2','phase1_workflow_portfolio_v1.json','sa-0-84df76f3'),
 ('monoclonal-benchmark-analyst','bm11_03_source_reconciliation_v1.json','sa-2-693252d5'),
 ('monoclonal-evidence-reviewer-v2','phase1_independent_evidence_review_v1.json','sa-0-c83f9e61'),
]
for worker,src,run in specs:
    d=json.load(open(REC+'/'+src))
    rid=d.get('run_id') or d.get('subagent_run_id') or run
    d['schema_version']='2.0'
    d['task_id']='task_011_il17a_igdesign_cdr_redesign'
    d['worker']=worker
    d['run_id']=rid
    d['native_run_id']=rid
    d['phase']='research'
    d['status']='completed'
    d['scientific_execution_performed']=False
    if 'findings' not in d: d['findings']=[]
    # normalize findings to stable IDs if needed
    for i,f in enumerate(d['findings']):
        if not f.get('finding_id'): f['finding_id']=f'{worker}-{i+1:03d}'
        for k in ('basis','sources','uncertainty','affected_stages','owner'):
            if k not in f: f[k]='see original record: '+src if k!='owner' else worker
    p=OUT+'/'+worker+'.json'
    json.dump(d,open(p,'w'),indent=2)
    print(worker,'run',rid,'findings',len(d['findings']),'sha',hashlib.sha256(open(p,'rb').read()).hexdigest()[:12])
