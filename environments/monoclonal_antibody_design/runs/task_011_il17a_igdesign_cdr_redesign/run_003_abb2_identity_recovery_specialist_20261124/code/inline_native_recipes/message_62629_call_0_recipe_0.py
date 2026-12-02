import json, hashlib, os
REC='/home/boltzmann10/new_agent_scienece_env/antibody_design/task_011_il17a_igdesign_cdr_redesign/benchmark_recovery_20261126T050919Z/research'
cands={
 'antigen-researcher-v2':['phase1_identity_gate_v1/phase1_identity_gate_record_v1.json','phase1_identity_reconciliation_v2/identity_reconciliation_v2_record.json'],
 'antibody-tool-scout-v2':['tool_scout_phase1_v1.json'],
 'antibody-workflow-scientist-v2':['phase1_workflow_portfolio_v1.json'],
 'monoclonal-benchmark-analyst':['bm11_03_source_reconciliation_v1.json'],
 'monoclonal-evidence-reviewer-v2':['phase1_independent_evidence_review_v1.json'],
}
for w,files in cands.items():
    for f in files:
        d=json.load(open(REC+'/'+f))
        print(w,'|',f.split('/')[-1],'| schema',d.get('schema_version'),'| worker',d.get('worker'),'| phase',d.get('phase'),'| run',d.get('run_id') or d.get('subagent_run_id'),'| status',d.get('status'),'| findings',len(d.get('findings',[])))
