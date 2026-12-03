import subprocess, sqlite3
NEW='/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task4_subagent/task_004_lcat_reference_fab_cdrh3_reconstruction/alternatives_without_epitope_abgen_20261124'
L='/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py'
ALL='s0-reuse-gate,s2-agcdr-submit,s3-realize,s4-freeze,s5-evaluate,s6-package,s7-csp-assess'
D=[
('workflow/update-wfb-agcdr-diff-full-graph-S0-S6','incorporated','WF-B adopted as run_006: agcdr_diff on S1 masked split, num_samples=8, num_steps=50, single-submit pilot semantics; H3-window scoring; EP8 dual-record for all non-H3 CDR edits','s0-reuse-gate,s2-agcdr-submit,s3-realize,s4-freeze,s5-evaluate,s6-package'),
('workflow/update-wfc-pool-resolution-and-rescope','incorporated','WF-C route a adopted as s7-csp-assess with declared pool dependency; route b only if run_006 terminally fails','s7-csp-assess'),
('workflow/update-portfolio-decision-summary','incorporated','Two-workflow portfolio confirmed','s6-package'),
('workflow/update-run-id-allocation','incorporated','run_006/run_007 allocated after fresh re-list; run_005 reserved','s6-package'),
('workflow/update-shared-skeleton-reaffirmed','incorporated','S0-S6 skeleton reused with verified artifacts','s4-freeze,s5-evaluate'),
('workflow/update-input-identities-reverified','incorporated','Input hashes re-verified','s2-agcdr-submit'),
('workflow/update-epitope-abgen-exclusion-mapped','incorporated','WF-A-specific findings retired; s2 epitope artifact evidence-only','s6-package'),
('benchmark/update-20261124-verdict','incorporated','EP1-EP9 contract UNCHANGED','s5-evaluate'),
('benchmark/update-20261124-decision6-pool','incorporated','Config-level pool substitution recorded prospectively','s2-agcdr-submit,s3-realize'),
('benchmark/update-20261124-decision3-track-scope','incorporated','Track-H3 only; EP8 dual-record','s5-evaluate'),
('benchmark/update-20261124-decision7-maxtokens-lapse','incorporated','Decision 7 lapses; recorded','s6-package'),
('benchmark/update-20261124-decision5-epitope','incorporated','Payload requirement lapses for WF-B; artifact evidence-only','s6-package'),
('benchmark/update-20261124-evaluators-and-bands','incorporated','Evaluator freezes unchanged','s5-evaluate'),
('scout/d1-20261124-agcdr-contract','incorporated','Exact payload frozen','s2-agcdr-submit'),
('scout/d1-20261124-agcdr-gap-undocumented','incorporated','Pilot hypothesis; single submission; inspect before scaling','s2-agcdr-submit'),
('scout/d1-20261124-abflow-checkpoints-verified','incorporated','CSP/ddG hashes verified','s7-csp-assess'),
('scout/d1-20261124-abflow-entrypoints-defects','incorporated','Direct CLI; api/ non-functional; surf cache reuse','s7-csp-assess'),
('scout/d1-20261124-abflow-ddg-dualpath','incorporated','pred_ddg auxiliary column separate from EP endpoints','s7-csp-assess'),
('scout/d1-20261124-abflow-env-toolchain','incorporated','Env pinned; lddt 2.2','s7-csp-assess'),
('scout/d1-20261124-abflow-input-format','incorporated','IMGT.H3=(105,117); CONTACT_DIST 6.6','s5-evaluate'),
('scout/d1-20261124-remote-alternatives','inapplicable','Not selected; fallback options only',''),
('scout/d1-20261124-local-alternatives','inapplicable','Renamed duplicates; excluded',''),
('scout/d1-20261124-missing-grants','inapplicable','No action',''),
('review/preflight-readiness-wfb-verdict','incorporated','Conditions accepted and implemented','s2-agcdr-submit'),
('review/preflight-readiness-wfc-verdict','incorporated','Conditions accepted; smoke test gate','s7-csp-assess'),
('review/preflight-integrity-three-child-records','incorporated','Verified at import','s0-reuse-gate'),
('review/preflight-identity-fields-audit','incorporated','Verified','s0-reuse-gate'),
('review/preflight-groundedness-agcdr-contract','incorporated','Verified','s2-agcdr-submit'),
('review/preflight-groundedness-input-artifacts','incorporated','Verified','s2-agcdr-submit'),
('review/preflight-distinctness-and-run-id-allocation','incorporated','Verified','s6-package'),
('review/preflight-contract-unchanged-determination','incorporated','Accepted','s5-evaluate'),
('review/preflight-no-leak-and-exclusion-compliance','incorporated','Maintained','s4-freeze'),
('review/preflight-scout-inflight-reconciliation','incorporated','Reconciled','s2-agcdr-submit'),
('review/preflight-chain-c-preexisting-imgt-gaps','incorporated','Noted for pilot interpretation','s2-agcdr-submit'),
('review/preflight-discrepancies-and-limits','incorporated','Recorded','s6-package'),
('antigen/cdrh3-boundary-convention-resolved','incorporated','IMGT tokens govern','s5-evaluate'),
('antigen/dataset-deposition-chain-mapping-verified','incorporated','Chain roles verified','s0-reuse-gate'),
('antigen/l4f-n5d-retained-and-far-from-mask','incorporated','62.17 A verified','s5-evaluate'),
('antigen/lcat-target-identity-verified','incorporated','In report','s6-package'),
('antigen/masked-input-rebuild-verification-plan','incorporated','Executed; artifacts reused','s0-reuse-gate'),
('antigen/no-released-train-leakage-for-5bv7','incorporated','Exposure ledger','s6-package'),
('antigen/paper-rmsd-definition-must-be-pinned','incorporated','EP3a/b/c labeling','s5-evaluate'),
('antigen/reference-exposure-and-leakage-control','incorporated','Barrier enforced','s4-freeze'),
('antigen/reference-fab-is-crystallization-tool-fab1-not-27c3','incorporated','Carried in report','s6-package'),
('antigen/structural-context-fab1-epitope-lid-glycans','incorporated','In report','s6-package'),
]
fails=0
for fid,dec,reason,stages in D:
    cmd=['python3',L,'--root',NEW,'decide','--finding-id',fid,'--decision',dec,'--reason',reason]
    if stages: cmd+=['--stages',stages]
    r=subprocess.run(cmd,capture_output=True,text=True)
    if r.returncode!=0:
        fails+=1; print('FAIL',fid,(r.stderr or r.stdout)[-140:])
print('fails:',fails)
con=sqlite3.connect(NEW+'/.execution/ledger.sqlite3')
unres=[r[0] for r in con.execute("SELECT id FROM findings WHERE decision IS NULL OR decision='clarification'")]
print('unresolved:',unres)
