from sci_tools import terminal
LEDGER='/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py'
PY='/home/boltzmann10/anaconda3/bin/python'
ROOT='/home/boltzmann10/new_agent_scienece_env/antibody_design/task_008_egfr_scfv_design'
decisions={
 'arv2_resume_001_frozen_identity':('incorporated','Frozen task/checkpoint hashes re-verified in MAIN; task unchanged (sha 7fda3b20...).','extract_and_e12'),
 'arv2_resume_002_antigen_identity':('incorporated','613-residue EGFR construct and cetuximab scFv reference identity confirmed from run inputs and PDBs.','extract_and_e12'),
 'arv2_resume_003_editable_mask':('incorporated','Declared Chothia CDR mask applied; all six candidates verified CDR-only edits in the corrected bundle.','extract_and_e12'),
 'arv2_resume_004_reusable_runs':('incorporated','run_001 and run_002 outputs reused without resubmission; no accepted job repeated.','extract_and_e12'),
 'arv2_resume_005_missing_bundle':('incorporated','Six-file egfr_results bundle assembled and hash-verified under task root.','bundle'),
 'ba-resume-001-matched-protocol':('incorporated','Pre-execution endpoint protocol and published-vs-executed separation applied in metrics/benchmark CSVs.','bundle'),
 'mev2_resume_001_task_identity':('incorporated','Task identity confirmed.','extract_and_e12'),
 'mev2_resume_002_reuse_completed_runs':('incorporated','Accepted runs reused, not regenerated.','extract_and_e12'),
 'mev2_resume_003_missing_bundle':('incorporated','Bundle created; earlier absence resolved.','bundle'),
 'mev2_resume_004_endpoint_evidence_gaps':('incorporated','E04-E11 extracted from accepted PDBs; E12 executed under same-contract code path.','extract_and_e12'),
 'mev2_resume_005_negative_result_valid':('incorporated','Honest negative interface result preserved; no favorable-model selection.','bundle'),
 'mev2_resume_006_published_value_separation':('incorporated','Published catalog ranges and experimental KD kept separate from executed values.','bundle'),
 'mev2_resume_007_workflow_feasibility':('incorporated','WF-A executed as minimum completion path with verified reusable metrics.','extract_and_e12'),
 'mev2_resume_008_conditional_wf_b':('incorporated','WF-B not launched; no duplicate AntiBMPNN panel or unverified evaluator substitution.','extract_and_e12'),
 'mev2_resume_009_prior_records_intact':('incorporated','Prior research findings preserved and imported through ledger APIs.','extract_and_e12'),
 'scout-v2:canonical-catalog':('incorporated','Canonical catalog reviewed; same-contract local E12 path selected, no unverified remote substitute.','extract_and_e12'),
 'scout-v2:execution-callables':('incorporated','No new Boltzmann submission needed; accepted jobs reused.','extract_and_e12'),
 'scout-v2:main-catalog-coverage':('incorporated','Tool coverage recorded; no missing operation blocked WF-A.','extract_and_e12'),
 'scout-v2:mpnn-native-missing':('incorporated','Native ProteinMPNN values reused from accepted run_002 rather than substituting a different tool.','extract_and_e12'),
 'scout-v2:workflow-requirements':('incorporated','Exact construct, chain maps, mask and single-chain scope used throughout.','extract_and_e12'),
 'wfs-001-portfolio-complete-workflow':('incorporated','WF-A selected and executed as the primary completion graph.','extract_and_e12'),
 'wfs-002-distinct-interface-workflow':('inapplicable','WF-B conditional branch not triggered; the completed WF-A yielded a valid negative interface result, so no second design hypothesis is needed for this completion task.','extract_and_e12'),
 'wfs-003-controls-and-readiness':('incorporated','All comparisons use matched reference and identical construct/preparation; controls verified.','bundle'),
}
for fid,(dec,reason,stages) in decisions.items():
    o=terminal(f'{PY} {LEDGER} --root {ROOT} decide --finding-id "{fid}" --decision {dec} --reason "{reason}" --stages {stages}')
    out=o['output'].strip()
    if '"decision"' not in out and '"ok"' not in out: print(fid,'=>',out[:200])
print('decisions applied')
o=terminal(f'{PY} {LEDGER} --root {ROOT} check-complete')
print('check-complete:',o['output'][:600])
