import hashlib, json, os
R='/home/boltzmann10/new_agent_scienece_env/antibody_design/task_011_il17a_igdesign_cdr_redesign/benchmark_recovery_20261126T050919Z/research'
for f in ['phase1_workflow_portfolio_v1.json','phase1_identity_reconciliation_v2/identity_reconciliation_v2_record.json','bm11_03_source_reconciliation_v1.json','tool_scout_phase1_v1.json','phase1_independent_evidence_review_v1.json','phase1_identity_gate_v1/phase1_identity_gate_record_v1.json']:
    p=R+'/'+f
    if os.path.isfile(p):
        print(f, hashlib.sha256(open(p,'rb').read()).hexdigest())
