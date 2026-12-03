import subprocess, json
R='/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task4_subagent/task_004_lcat_reference_fab_cdrh3_reconstruction'
L='/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py'

# Dispositions: (finding_id, decision, reason, stages)
D=[
# WF-A core -> incorporated into plan stages
('workflow/run-005-epitope-abgen-antibmpnn','incorporated','WF-A adopted as run_005_epitope_abgen_antibmpnn_h3; stages s0-s8 frozen in plan sha 55a9b6a3; epitope_abgen PDB-mode payload + AntiBMPNN designed-backbone conditioning distinct from run_001-004','s0-masked-input,s1-adapter-split,s2-epitope-derivation,s3-evalcontract-freeze,s4-epitope-abgen,s4b-renumber,s5-antibmpnn-seqdesign,s6-candidate-freeze,s7-evaluation,s8-packaging'),
('workflow/shared-skeleton-S0-S4','incorporated','Shared S0-S6 skeleton mapped to plan stages s0..s8; masked source = dataset_5bv7.pdb bfaa5a0e (not deposited 5BV7.pdb)','s0-masked-input,s1-adapter-split,s6-candidate-freeze,s7-evaluation,s8-packaging'),
('workflow/epitope-residues-nonleaking-derivation','incorporated','Primary masked-proximity derivation executed at 10.0 A cutoff -> 31 residues (A:39-74, A:115, A:117), frozen in runs/s2_epitope/epitope_masked_proximity.json before submission','s2-epitope-derivation,s4-epitope-abgen'),
('workflow/max-tokens-budget-risk','incorporated','max_tokens=416 (contract max) with pre-declared crop-fallback rule recorded in s4 parameters: on failure/crop record behavior and adapter-handle with epitope-proximal sub-complex from masked input only; no blind resubmission','s4-epitope-abgen'),
('workflow/antibmpnn-window-adapter','incorporated','s4b-renumber stage: per-backbone IMGT renumber, C104/C118 anchors, one-based window; gate = post-design zero out-of-mask sequence edits (EP8)','s4b-renumber,s5-antibmpnn-seqdesign,s7-evaluation'),
('workflow/controls-package','incorporated','Copied-reference control only post-freeze as labeled identity_to_native row; remerge check in s0 gate executed (byte-identical); seed/ranking disclosed pre-freeze; exposure ledger in s6/s7 artifacts','s0-masked-input,s6-candidate-freeze,s7-evaluation'),
('workflow/main-open-decisions','conflict_resolved','All eight decisions recorded: CAAR 6.6 A; DockQ v1-only (v2 unavailable, no install w/o approval); Track-H3 only (WF-B/C not planned; multi-CDR N/A); plugin pinned 5e04752af021f2a7/env 0e455678de25453da64d919392205c35 module sha 753ca5a4; epitope = primary 10.0 A masked-proximity set; pool 8 backbones x 32 seqs, seed 20261123; max_tokens 416 + crop rule; evaluator set frozen with hashes','s3-evalcontract-freeze,s4-epitope-abgen,s5-antibmpnn-seqdesign'),
('workflow/next-run-id-recommendation','incorporated','run_005_epitope_abgen_antibmpnn_h3 created after fresh re-listing of configs/src/results (exactly run_001-004 present); config written','s8-packaging'),
('workflow/distinctness-map-and-portfolio-size','incorporated','Portfolio = 1 primary executed workflow (WF-A); WF-B/WF-C remain research-recommended conditionals not executed unless run_005 generation fails (replacement path via block/replace-stage)','s4-epitope-abgen,s5-antibmpnn-seqdesign'),
('workflow/resource-classification','incorporated','s4/s5 remote (no local GPU hold); local fallbacks (ProteinMPNN/AntiBMPNN local) would take shared_gpu_stage.lock','s4-epitope-abgen,s5-antibmpnn-seqdesign'),
('workflow/run-006-agcdr-diff-gap-input','inapplicable','WF-B conditional successor not executed: run_005 generation proceeding; 2026-11-20 unmasked agcdr_diff run already disclosed H3 passthrough/detachment, making a gap-input repeat low-value; retained as replacement option only',''),
('workflow/run-007-independent-folding-selection','inapplicable','WF-C conditional successor not executed in this run; requires checkpoint smoke test under GPU lock; retained as future validation-distinct track',''),
# benchmark protocol -> incorporated
('benchmark/endpoint-table','incorporated','EP1-EP9 endpoint definitions frozen verbatim in plan endpoints','s7-evaluation'),
('benchmark/rmsd-discrepancy-resolution','incorporated','EP3a/b/c as three separate labeled columns; no exact-reproduction claim vs 8.25 aggregate; Table1/Table2 never merged','s7-evaluation,s8-packaging'),
('benchmark/aggregates-not-case-values','incorporated','Aggregates only as labeled context bands in benchmark_comparison.csv; no per-5BV7 expected values invented','s8-packaging'),
('benchmark/prior-run-comparability-map','incorporated','Comparability map governs cross-run table: prior numbers reference-only, cutoff-matched comparisons only','s8-packaging'),
('benchmark/freeze-rules','incorporated','s6 freeze manifest before unseal; information barrier enforced (masked inputs only until freeze); identity-to-native flagged','s6-candidate-freeze,s7-evaluation'),
('benchmark/expected-missing-list','incorporated','Expected-missing categories carried into metrics.json and report (missing is never zero)','s7-evaluation,s8-packaging'),
('benchmark/eval-coverage-sequence-recovery','incorporated','AAR position-wise 19-denominator; CAAR 6.6 A contact set from native computed once; full-chain diff EP8','s7-evaluation'),
('benchmark/eval-coverage-structural-metrics','incorporated','EP3a/b/c + EP3d/e (N/A Track-H3); TM 0-1 normalized; lDDT all-atom where sidechains; icode-aware maps; missing = UNAVAILABLE','s7-evaluation'),
('benchmark/eval-coverage-interface-metrics','incorporated','DockQ v1 h3-only form; contacts 6.6 A; clashes 2.0 A with denominators; failures excluded not zeroed','s7-evaluation'),
('benchmark/eval-coverage-constraints-integrity','incorporated','EP8/EP9 implementations included in evaluator scope','s7-evaluation'),
('benchmark/input-barrier-verified','incorporated','Fresh S0 rebuild executed from bfaa5a0e source with fresh gate (all checks pass); prior gate used only as provenance reference','s0-masked-input'),
('benchmark/protocol-adoption-ready','incorporated','Protocol adopted with the three MAIN decisions recorded (6.6 A cutoff; v1-only DockQ; Track-H3 scope)','s3-evalcontract-freeze,s7-evaluation'),
# scout
('scout/epitope-abgen-h3-primary','incorporated','Selected as s4 tool; PDB-mode anyOf branch; input_path mode avoided (execution_blocked)','s4-epitope-abgen'),
('scout/antibmpnn-endpoint','incorporated','Selected as s5 tool on designed backbones; one-based window semantics; C-terminal-drop artifact guarded by s4b','s5-antibmpnn-seqdesign'),
('scout/agcdr-diff-conditional','inapplicable','Not selected this run; prior unmasked run already characterized; conditional fallback only',''),
('scout/boltzmann-grants-verified','incorporated','MAIN connector grants confirmed (upload/submit/status/download) — used for s4/s5','s4-epitope-abgen,s5-antibmpnn-seqdesign'),
('scout/eval-coverage-gap','incorporated','Gap covered by local verified endpoints per cluster verdicts','s7-evaluation'),
('scout/eval-local-verified','incorporated','Local evaluator set frozen in s3 with hashes','s3-evalcontract-freeze,s7-evaluation'),
('scout/prior-endpoints-frozen','incorporated','Prior endpoints (AbFlow repo commit df39b478, binaries) pinned by hash','s3-evalcontract-freeze'),
('scout/tooluniverse-keyless','inapplicable','ToolUniverse installed but keyless — nonselection reason recorded; not used',''),
('scout/nonselection-reasons','incorporated','Nonselection reasons carried into report (igdesign NOT_CONFIRMED conditioning; CDR_Generator sequence-only; rfdiffusion wrong semantics; ppiflowantibody leak; etc.)','s8-packaging'),
('scout/opensource-alternatives','incorporated','Local fallbacks documented (ProteinMPNN/AntiBMPNN local under GPU lock)','s5-antibmpnn-seqdesign'),
('scout/input-fit-5bv7','incorporated','Input fit checks executed in s0/s1/s2 gates','s0-masked-input,s1-adapter-split,s2-epitope-derivation'),
('scout/research-dir-grant','inapplicable','No action needed: research artifacts written and verified within the task directory',''),
('scout/evalcov-cluster1-sequence-recovery','incorporated','Covered by evaluate_run005 EP1/EP2 implementation','s7-evaluation'),
('scout/evalcov-cluster2-structural-metrics','incorporated','EP3a fresh script + EP3b fresh script + local TM/lDDT; lddt binary pinned','s7-evaluation'),
('scout/evalcov-cluster3-interface-metrics','incorporated','DockQ v1 bundled; v2 declared unavailable','s7-evaluation'),
('scout/evalcov-cluster4-constraints-integrity','incorporated','EP8/EP9 in evaluator','s7-evaluation'),
('scout/evalcov-exception-swallowing-override','incorporated','Record-and-exclude policy overrides cal_metrics.py:133 zeroing','s7-evaluation'),
('scout/evalcov-overall-decision-and-freeze-list','incorporated','Evaluator freeze list recorded in s3 evalcontract','s3-evalcontract-freeze'),
# antigen
('antigen/cdrh3-boundary-convention-resolved','incorporated','IMGT 105-117 token set used in mask and evaluators','s0-masked-input,s7-evaluation'),
('antigen/dataset-deposition-chain-mapping-verified','incorporated','Chain roles C/B/A + dataset-identical coordinates verified in s0 gate','s0-masked-input'),
('antigen/l4f-n5d-retained-and-far-from-mask','incorporated','A4 PHE/A5 ASP verified; min dist to chain C 62.17 A recorded in s0 gate','s0-masked-input,s7-evaluation'),
('antigen/lcat-target-identity-verified','incorporated','LCAT identity carried into report','s8-packaging'),
('antigen/masked-input-rebuild-verification-plan','incorporated','Executed as s0 with fresh gate','s0-masked-input'),
('antigen/no-released-train-leakage-for-5bv7','incorporated','Exposure ledger records: 0/3227 train matches; homolog/generator exposure unverified','s6-candidate-freeze,s7-evaluation,s8-packaging'),
('antigen/paper-rmsd-definition-must-be-pinned','incorporated','Pinned via EP3a/b/c variant labeling','s7-evaluation'),
('antigen/reference-exposure-and-leakage-control','incorporated','Barrier enforced; exposure recorded per run','s6-candidate-freeze'),
('antigen/reference-fab-is-crystallization-tool-fab1-not-27c3','incorporated','Fab1 identity correction carried in every report and metrics.json','s7-evaluation,s8-packaging'),
('antigen/structural-context-fab1-epitope-lid-glycans','incorporated','Structural context in report; epitope choice consistent with lid region','s8-packaging'),
# review
('review/records-verified-consistent','incorporated','All six records verified by MAIN hash check before import',''),
('review/benchmark-digest-supersession','conflict_resolved','On-disk benchmark record digest confirmed 895f7a54 (supersession resolved); imports used the final file',''),
('review/case-facts-independently-verified','incorporated','Case facts re-verified by MAIN during S0 gate execution','s0-masked-input'),
('review/catalog-bounds-provenance','incorporated','Module markdown bounds (samples_per_task 1-16, seed, max_tokens 32-416) treated as documented bounds; live schema re-read at submission','s4-epitope-abgen'),
('review/eval-coverage-verdicts-confirmed','incorporated','Confirmed evaluator set frozen in s3','s3-evalcontract-freeze'),
('review/fab1-identity-source-backed','incorporated','Carried in report','s8-packaging'),
('review/grant-asymmetry-no-integrity-impact','inapplicable','No integrity action required; asymmetry documented',''),
('review/leakage-claim-scope-accurate','incorporated','Leakage claim scope carried in exposure ledger','s8-packaging'),
('review/readiness-flags-open','incorporated','C1-C8 executed: plugin pinned, config frozen, fresh gate, non-leaking epitope, eval contract frozen (this disposition set); s4 qualified submission next','s4-epitope-abgen'),
('review/readiness-verdict-ready-with-conditions','incorporated','READY-WITH-CONDITIONS accepted; all binding conditions satisfied or scheduled before submission',''),
('review/records-verified-consistent','incorporated','Duplicate disposition guard',''),
('review/run-id-space-and-distinctness-verified','incorporated','run_005 confirmed next ID by fresh listing','s8-packaging'),
('review/transport-truncation-no-loss','inapplicable','No loss; on-disk records complete',''),
]
seen=set()
cmds=[]
for fid,dec,reason,stages in D:
    if fid in seen: continue
    seen.add(fid)
    cmd=['python3',L,'--root',R,'decide','--finding-id',fid,'--decision',dec,'--reason',reason]
    if stages: cmd+=['--stages',stages]
    r=subprocess.run(cmd,capture_output=True,text=True)
    ok = r.returncode==0
    if not ok: print('FAIL',fid,r.stderr[-200:] if r.stderr else r.stdout[-200:])
print('resolved:',len(seen))
import sqlite3
con=sqlite3.connect(R+'/.execution/ledger.sqlite3')
unres=[r[0] for r in con.execute("SELECT id FROM findings WHERE decision IS NULL OR decision='clarification'")]
print('unresolved remaining:',unres)
