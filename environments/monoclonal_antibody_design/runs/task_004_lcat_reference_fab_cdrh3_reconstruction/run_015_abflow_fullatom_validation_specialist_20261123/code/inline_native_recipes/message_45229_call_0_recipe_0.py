import subprocess, json, sqlite3
NEW='/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task4_subagent/task_004_lcat_reference_fab_cdrh3_reconstruction/alternatives_without_epitope_abgen_20261124'
L='/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py'
D=[
# WF-B core
('workflow/update-wfb-agcdr-diff-full-graph-S0-S4','incorporated','WF-B adopted as run_006_agcdr_diff_gap_input_h3: agcdr_diff on S1 masked split (antibody 1a1b79dd, antigen d532ebca), num_samples=8, num_steps=50, single-submit pilot semantics; all-CDR outputs scored H3-window-only with EP8 recording every non-H3 edit','s2-agcdr-submit,s3-realize,s4-freeze,s5-evaluate,s6-package'),
('workflow/update-wfc-pool-resolution-and-rescope','incorporated','WF-C rescope adopted: route a (independent CSP/ddG assessment of run_006 frozen pool) preferred; route b single-fold lane only if run_006 terminally fails; dependency declared in run_007 config with pool sha+timestamp','s7-csp-assess'),
('workflow/update-portfolio-decision-summary','incorporated','Two-workflow post-exclusion portfolio confirmed; no additional lane (distinctness bar documented)',''),
('workflow/update-run-id-allocation','incorporated','run_006/run_007 allocated after fresh re-list; run_005 stays reserved for excluded WF-A','s6-package'),
('workflow/update-shared-skeleton-reaffirmed','incorporated','S0-S6 skeleton reused; s0/s1 artifacts reused with verified hashes; S4 freeze before unseal; EP1-EP9 columns','s4-freeze,s5-evaluate'),
('workflow/update-input-identities-reverified','incorporated','All input hashes re-verified by MAIN during gate; same values used','s2-agcdr-submit'),
('workflow/update-epitope-abgen-exclusion-mapped','incorporated','WF-A-specific findings retired to historical; s2 epitope artifact retained as evidence only; pool pin substituted at config level',''),
# benchmark analyst
('benchmark/update-20261124-verdict','incorporated','Frozen EP1-EP9 contract applies UNCHANGED to WF-B/WF-C; no relaxation','s5-evaluate'),
('benchmark/update-20261124-decision6-pool','incorporated','Config-level pool substitution: agcdr_diff num_samples=8/num_steps=50 + AntiBMPNN generation_count=32 seed 20261123 recorded prospectively in run_006 config and ledger','s2-agcdr-submit,s3-realize'),
('benchmark/update-20261124-decision3-track-scope','incorporated','Track-H3 only; H3-window scoring; EP8 dual-record for all non-H3 CDR edits; EP3d/EP3e N/A','s5-evaluate'),
('benchmark/update-20261124-decision7-maxtokens-lapse','incorporated','Decision 7 (max_tokens) lapses with epitope_abgen exclusion; recorded',''),
('benchmark/update-20261124-decision5-epitope','incorporated','Decision 5 payload requirement lapses for WF-B (no epitope field in agcdr_diff schema); s2 artifact retained as provenance evidence',''),
('benchmark/update-20261124-evaluators-and-bands','incorporated','Evaluator freezes unchanged; EP3b script path note recorded','s5-evaluate'),
# scout
('scout/d1-20261124-agcdr-contract','incorporated','Exact payload frozen: job_name agcdr_diff, 4 required fields, no seed/mask fields','s2-agcdr-submit'),
('scout/d1-20261124-agcdr-gap-undocumented','incorporated','Gap acceptance is the pilot hypothesis: one bounded submission, inspect numbering/passthrough/error before scaling; negative-control precedent applied','s2-agcdr-submit'),
('scout/d1-20261124-abflow-checkpoints-verified','incorporated','CSP/ddG checkpoint hashes verified for WF-C','s7-csp-assess'),
('scout/d1-20261124-abflow-entrypoints-defects','incorporated','Direct CLI routes (struct_generate.py) to be used; api/ non-functional at df39b478; msms/foldx5 absent -> surf caches reused via --surf_file','s7-csp-assess'),
('scout/d1-20261124-abflow-ddg-dualpath','incorporated','ddG auxiliary column via evaluation/pred_ddg.py (chain-agnostic WT/MUT) kept separate from EP endpoints','s7-csp-assess'),
('scout/d1-20261124-abflow-env-toolchain','incorporated','abflow_benchmark env pinned; lddt 2.2; no msms -> released surf cache','s7-csp-assess'),
('scout/d1-20261124-abflow-input-format','incorporated','configs.py IMGT.H3=(105,117) matches frozen mask; CONTACT_DIST 6.6 matches CAAR cutoff','s5-evaluate'),
('scout/d1-20261124-remote-alternatives','inapplicable','rfdiffusion_proteinmpnn/AntiBMPNN-lane alternatives not selected: no H3-only mask / sequence-only; recorded as fallback options only',''),
('scout/d1-20261124-local-alternatives','inapplicable','DiffAb/AbFlow local re-runs are renamed duplicates of run_001/run_002; excluded by distinctness bar',''),
('scout/d1-20261124-missing-grants','inapplicable','ToolUniverse tier unavailable (keyless); msms/foldx5 installs not requested; no action',''),
# review
('review/preflight-readiness-wfb-verdict','incorporated','WF-B READY-WITH-CONDITIONS accepted; conditions: fresh re-list, config pins, single-submit pilot semantics','s2-agcdr-submit'),
('review/preflight-readiness-wfc-verdict','incorporated','WF-C READY-WITH-CONDITIONS accepted; route a preferred; smoke test under GPU lock before scaling','s7-csp-assess'),
('review/preflight-integrity-three-child-records','incorporated','Hashes verified by MAIN during packet import',''),
('review/preflight-identity-fields-audit','incorporated','Identity fields verified; workflow-scientist native_run_id supplied via coordinator packet',''),
('review/preflight-groundedness-agcdr-contract','incorporated','Contract re-verified against canonical contracts file','s2-agcdr-submit'),
('review/preflight-groundedness-input-artifacts','incorporated','Input hashes re-verified','s2-agcdr-submit'),
('review/preflight-distinctness-and-run-id-allocation','incorporated','run_006/007 confirmed free; distinctness intact',''),
('review/preflight-contract-unchanged-determination','incorporated','UNCHANGED determination accepted','s5-evaluate'),
('review/preflight-no-leak-and-exclusion-compliance','incorporated','No-leak and exclusion compliance verified; maintained in execution',''),
('review/preflight-scout-inflight-reconciliation','incorporated','Scout return reconciled; both flags resolved',''),
('review/preflight-chain-c-preexisting-imgt-gaps','incorporated','Pre-existing IMGT gaps (9->11, 30->35, 59->62, 72->74) noted for pilot interpretation; not a readiness change','s2-agcdr-submit'),
('review/preflight-discrepancies-and-limits','incorporated','Discrepancies recorded; analyst range notation resolved by authoritative artifact list',''),
# antigen (retained) - all previously resolved semantics
('antigen/cdrh3-boundary-convention-resolved','incorporated','IMGT 105-117 token set governs mask and evaluators','s5-evaluate'),
('antigen/dataset-deposition-chain-mapping-verified','incorporated','Chain roles C/B/A verified',''),
('antigen/l4f-n5d-retained-and-far-from-mask','incorporated','A4 PHE/A5 ASP; 62.17 A from mask','s5-evaluate'),
('antigen/lcat-target-identity-verified','incorporated','LCAT identity in report','s6-package'),
('antigen/masked-input-rebuild-verification-plan','incorporated','Executed as s0 (reused verified artifacts)',''),
('antigen/no-released-train-leakage-for-5bv7','incorporated','Exposure ledger: 0/3227 train matches; generator exposure unverified','s6-package'),
('antigen/paper-rmsd-definition-must-be-pinned','incorporated','EP3a/b/c variant labeling','s5-evaluate'),
('antigen/reference-exposure-and-leakage-control','incorporated','Barrier enforced',''),
('antigen/reference-fab-is-crystallization-tool-fab1-not-27c3','incorporated','Fab1 correction carried in all reports','s6-package'),
('antigen/structural-context-fab1-epitope-lid-glycans','incorporated','Structural context in report','s6-package'),
]
for fid,dec,reason,stages in D:
    cmd=['python3',L,'--root',NEW,'decide','--finding-id',fid,'--decision',dec,'--reason',reason]
    if stages: cmd+=['--stages',stages]
    r=subprocess.run(cmd,capture_output=True,text=True)
    if r.returncode!=0: print('FAIL',fid,(r.stderr or r.stdout)[-160:])
con=sqlite3.connect(NEW+'/.execution/ledger.sqlite3')
unres=[r[0] for r in con.execute("SELECT id FROM findings WHERE decision IS NULL OR decision='clarification'")]
print('unresolved:',unres)
