import sqlite3, json, subprocess, sys
LEDGER='/home/boltzmann10/anaconda3/bin/python /home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py --root /home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task1_subagent/execution'
db=sqlite3.connect('.execution/ledger.sqlite3')
rows=[r[0] for r in db.execute('SELECT id FROM findings ORDER BY id')]

# (finding -> decision, reason, stages)
D='''AG-001|incorporated|Frozen task/benchmark hash manifest is recorded in plan S0 prep_manifest.json; verified again this session (task 7705b662..., reference.md 8079220f...).|S0_prep_freeze
AG-002|incorporated|HER2 607-aa ECD construct identity and 581-modelled residue map adopted as the frozen antigen context (D0); gaps recorded in prep manifest.|S0_prep_freeze
AG-003|incorporated|Reference VH 120aa / VL 107aa strings adopted as the byte-identity targets in SP-3 candidate verification (S2).|S2_candidate_qc
AG-004|incorporated|Canonical 19-residue <5A crystal epitope set and 47 contact pairs adopted as the frozen retention targets (S7, D7).|S7_retention_geometry
AG-005|incorporated|Published Ab-SELDON REF15 endpoints are R2 source-reported-control-only rows with construct_scope labelling; no construct-matched reproduction claimed.|S8_benchmark_shortlist_bundle
AG-006|incorporated|D0 frozen: full deposited ECD 607-aa construct (single pinned 1n8z.pdb ed934d36...).|S0_prep_freeze
AG-007|incorporated|D2 frozen: mask (a) only (47 positions, no disulfide Cys); mask (b) banned; no extension - the 4 fixed wild-type positions retain reference contacts conservatively.|S0_prep_freeze,S2_candidate_qc
AG-008|incorporated|EV-0 lane gate (S3) is designed against this: unmodified reference submitted first, trimer + explicit pairs required, retention on the trimeric record.|S3_ev0_reference_lane
AG-009|incorporated|Retention metrics A-D and the <5.0A heavy-atom rule adopted as the epitope_retention endpoint (D7 thresholds frozen pre-scoring).|S7_retention_geometry
AG-010|incorporated|Namespace '1n8z_deposited_sequential' declared once in mask_declaration.json; every position-bearing artifact carries it.|S0_prep_freeze
AG-011|incorporated|Residual uncertainties folded into plan: trimer semantics verified at EV-0; REF15 non-comparability labelled; StaB-ddG OUT (B2); glycan context documented in report.|S8_benchmark_shortlist_bundle
AG-012|incorporated|run_001 comparison rows are historical-context rows (R4) annotated with the half-chain-dimer caveat; new report states the metric redefinition explicitly.|S8_benchmark_shortlist_bundle
BA-001|incorporated|Matched-protocol rule set (a-g) encoded in S3/S5/S6/S7: one construct, frozen lanes, identical payload format, reference in every batch, per-chain records mandatory.|S3_ev0_reference_lane,S5_structure_candidates,S6_confidence_energy,S7_retention_geometry
BA-002|incorporated|Endpoint units/directions/derivations frozen in endpoint definitions (kcal/mol, 0-1, derived Kd labelled); no cross-family conversion or pooling.|S6_confidence_energy,S8_benchmark_shortlist_bundle
BA-003|incorporated|Comparability decision enum adopted verbatim in the S8 row plan (R1-R4).|S8_benchmark_shortlist_bundle
BA-004|incorporated|Minimal-tier coverage list mapped: items 1-6 are the required endpoints pairing_mask_integrity, interface_confidence, cdr_local_confidence, prodigy_interaction_energy, epitope_retention, geometry_clash_qc; recommended tier attempted post-primary without blocking.|S2_candidate_qc,S6_confidence_energy,S7_retention_geometry
BA-005|incorporated|run_001 reuse rules respected: run_001 appears only as R4 historical rows under its own run ID; no raw artifacts reused as new-run inputs (different generator).|S8_benchmark_shortlist_bundle
BA-006|incorporated|Residue-ID overlap replaced by AG-009 metrics A-D; run_001's 0-6.2% values annotated as measured on half-chain dimers (R4 caveat).|S7_retention_geometry
BA-007|incorporated|Both VH-HER2 and VL-HER2 records are required per construct; missing record = missingness not zero (endpoint definitions).|S3_ev0_reference_lane,S5_structure_candidates
BA-008|incorporated|Slot decision: run_002_igdesign_codesign verified still empty at population time; populated only with genuine igdesign WF-A evidence.|S0_prep_freeze
BA-009|incorporated|All nine uncertainty items adjudicated: REU non-comparable (R2/R3), StaB-ddG OUT until sign control (B2), crystal set re-frozen in prep manifest, humanness unresolved-not-zero, and the remaining items recorded in plan/report.|S8_benchmark_shortlist_bundle
ER-001|conflict_resolved|BA-record digest drift recorded as an integrity event: current bytes 6b2211cc... verified hash-correct on disk and used for import; native ledger discrepancy retained as unresolved provenance note, content intact per ER-003 field-equality check. No recomputation performed.|integrity
ER-002|conflict_resolved|reference.md digest conflict closed as a transcription error (SC-018/WF-011): recomputed authoritative digest 8079220f... == frozen contract; disk and contract agree.|S0_prep_freeze
ER-003|incorporated|No-loss consolidation confirmed: 41 leaf findings imported under their own native run IDs; the 9 byte-identical BA copies in the WF record deduplicated with a consolidation note; 68 unique findings in ledger, none discarded.|integrity
ER-004|incorporated|Matched-protocol rules verified adequate and encoded in the frozen plan (S3-S7 identical treatment of reference and candidates).|S3_ev0_reference_lane
ER-005|incorporated|Mask/namespace plan frozen in mask_declaration.json (S0) with disulfide protections asserted in S2.|S0_prep_freeze,S2_candidate_qc
ER-006|incorporated|Published-value firewall encoded in the S8 row plan (R2 empty new-result fields; R3 non-comparable labels).|S8_benchmark_shortlist_bundle
ER-007|incorporated|EV-0 epitope-retention gate adopted as S3 with the lane-change rule (never threshold change).|S3_ev0_reference_lane
ER-008|incorporated|VL-HER2 record requirement enforced in S3/S5 (missing record = missingness).|S3_ev0_reference_lane
ER-009|incorporated|Exclusions honored in plan: epitope_abgen doc 6aff4f14... never resubmitted; CDR_Generator excluded; Thermal_MPNN classified as evaluation-only.|S1_generate_igdesign
ER-010|incorporated|GPU-lock plan adopted: shared_gpu_stage.lock used only for bounded local heavy stages (local twins); platform jobs lock-free; resources checked before each local stage.|S5_structure_candidates
ER-011|incorporated|Run-ID allocation frozen: run_002_igdesign_codesign populated only after live re-verification of emptiness (done at S0/S1 population).|S0_prep_freeze
ER-012|incorporated|Seven workflow-scientist blockers adjudicated: BA identity event recorded (ER-001), reference.md conflict closed (ER-002), EV-0 lane gate scheduled, GPU lock created at first bounded local stage, StaB-ddG OUT (B2), run-ID resolved, remaining items in plan/report.|integrity
ER-013|incorporated|Readiness verdict adopted: WF-A executes as run_002 with the EV-0 condition as the first execution step; WF-B/WF-C retained as portfolio proposals (not in this frozen plan).|S0_prep_freeze
SC-001|incorporated|Primary generator igdesign adopted (S1) with the documented contract traps: B/A/C relabel in S0, fixed-position-set verification before/at candidate QC.|S1_generate_igdesign
SC-002|incorporated|Local igdesign twin registered as the same-operation alternative (fp16 6-patch recipe, GPU lock, RAM constraint respected).|S1_generate_igdesign
SC-003|inapplicable|agcdr_diff is WF-B (backbone resampling) - distinct hypothesis reserved as run_003 portfolio proposal, not executed in this fixed-backbone run (D5).|S0_prep_freeze
SC-004|inapplicable|ppiflowantibody is WF-C - reserved as run_004 portfolio proposal, not executed in this run (D5).|S0_prep_freeze
SC-005|inapplicable|rfdiffusion_proteinmpnn is the conditional fourth route - not selected for this run; retained as portfolio context.|S0_prep_freeze
SC-006|incorporated|CDR_Generator exclusion honored (heavy-only, no VL/antigen conditioning).|S1_generate_igdesign
SC-007|incorporated|epitope_abgen permanent exclusion honored: doc 6aff4f14ed8fe7fa991f8ad9 never resubmitted anywhere in this plan.|S1_generate_igdesign
SC-008|incorporated|Thermal_MPNN classified as evaluation-only (not a generator); not required by the frozen endpoints; may be attempted post-primary without blocking.|S6_confidence_energy
SC-009|inapplicable|AntiBMPNN re-conditioning is the weak-distinctness fallback; not selected - WF-A uses igdesign (hypothesis-distinct); AntiBMPNN only permissible for WF-B/WF-C sequence steps (not in this plan).|S1_generate_igdesign
SC-010|incorporated|Boltz2 pair-scheduling semantics adopted: separate [VH,HER2] and [VL,HER2] submissions plus trimer; record granularity verified at EV-0.|S3_ev0_reference_lane
SC-011|incorporated|Prodigy chain-group semantics ['H','A']/['L','A'] adopted for per-interface dG.|S6_confidence_energy
SC-012|incorporated|Stability-Binding DDG OUT of this run (sign-convention control unresolved, B2); reported as not run, never zeros.|S8_benchmark_shortlist_bundle
SC-013|incorporated|Mol_Probity/tm_align recorded as recommended-tier (post-primary, non-blocking, first-chain semantics guarded).|S7_retention_geometry
SC-014|incorporated|Antibody_Numbering cross-check adopted in S2; Antibody_Prediction property screens are post-primary, never ranking evidence.|S2_candidate_qc
SC-015|incorporated|No REF15/Rosetta route exists: R2/R3 non-comparability labelling is the frozen benchmark policy; no local PyRosetta invented.|S8_benchmark_shortlist_bundle
SC-016|incorporated|Provider order honored: Boltzmann first (igdesign/Boltz2/Prodigy), ToolUniverse metadata empty (recorded limitation), open-source local twins as same-operation alternatives only.|S1_generate_igdesign
SC-017|incorporated|Catalog read-grant resolution recorded; the 11:47 snapshot sidecars remain the discovery evidence; live re-export attempted and recorded as not_persisted (metadata limitation).|S0_prep_freeze
SC-018|conflict_resolved|Superseded by ER-002 recomputation: on-disk reference.md == frozen contract digest (8079220f...); the c-vs-d one-char difference was a transcription error in worker prose, not a file change.|S0_prep_freeze
SC-019|incorporated|Empty-scaffold name claim treated as a reservation; live re-verified empty before populating run_002_igdesign_codesign.|S0_prep_freeze
SC-020|incorporated|Benchmark coverage mapping adopted into the endpoint set (all three authoritative criteria mapped to tools).|S6_confidence_energy,S7_retention_geometry
WF-001|incorporated|Portfolio adopted: WF-A executed as run_002; WF-B/WF-C reserved as scientifically distinct follow-on proposals (run_003/run_004) outside this frozen plan.|S0_prep_freeze
WF-002|incorporated|WF-A graph frozen as stages S0-S9 with the stated hypothesis, controls, endpoints and fallbacks.|S0_prep_freeze
WF-003|inapplicable|WF-B reserved as run_003 portfolio proposal (D5: no backbone movement in this run).|S0_prep_freeze
WF-004|inapplicable|WF-C reserved as run_004 portfolio proposal (D5).|S0_prep_freeze
WF-005|incorporated|Same-operation alternatives frozen: platform igdesign <-> local twin (venue switch only); no cross-family substitution mid-run.|S1_generate_igdesign
WF-006|incorporated|SP-0..SP-4 preparation frozen in S0/S2 (hash manifest, B/A/C relabel, mask (a) declaration, hard asserts, dedupe).|S0_prep_freeze,S2_candidate_qc
WF-007|incorporated|Run-ID plan adopted: run_002 only if still empty (re-verified), never overwrite run_001; run_003/run_004 names reserved for WF-B/WF-C.|S0_prep_freeze
WF-008|incorporated|EV-0..EV-6 ladder frozen: EV-0 reference-first lane gate (S3), EV-1 identical-format predictions (S5), EV-2/3 confidence+Prodigy (S6), EV-4/5 retention+clashes (S7); EV-6 recommended tier post-primary.|S3_ev0_reference_lane,S5_structure_candidates,S6_confidence_energy,S7_retention_geometry
WF-009|incorporated|Priority order adopted: WF-A first (fixed-backbone task reading, highest adapter maturity, cheapest execution).|S0_prep_freeze
WF-010|incorporated|D0-D7 all frozen with evidence-backed defaults in the plan's frozen_decisions block (D5 = no backbone movement this run).|S0_prep_freeze
WF-011|incorporated|Integrity synthesis adopted: BA-record digest drift retained as a provenance note (ER-001); reference.md conflict closed (ER-002); builder-drift noted.|integrity
WF-012|incorporated|R1-R4 row plan adopted as the benchmark_comparison_rows endpoint definition.|S8_benchmark_shortlist_bundle
WF-013|incorporated|Conflicts adjudicated: C1 closed (ER-002); C2 resolved by AG-009 metric redesign + lane fix; C3 = D7 thresholds frozen pre-scoring; C4/WF-005 alternatives are same-operation venue switches; C5 thresholds frozen as stated (recall_A>0 EV-0 gate; PASS gate 0.5/2-of-3/3).|S7_retention_geometry
WF-014|incorporated|Research-only boundary confirmed: no scientific tool executed during research; MAIN executes now under this plan.|S1_generate_igdesign'''
import collections
dec={line.split('|')[0]:tuple(line.split('|')[1:]) for line in D.strip().splitlines()}
missing=[f for f in rows if f not in dec]
print('missing:',missing)
fails=[]
for fid,(_,reason,stages) in sorted(dec.items()):
    args=LEDGER.split()+['decide','--finding-id',fid,'--decision',_[0],'--reason',reason,'--stages']+stages.split(',')
    r=subprocess.run(args,capture_output=True,text=True)
    if r.returncode: fails.append((fid,r.stdout,r.stderr))
print('failures:',fails)
