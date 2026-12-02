# Task 15: specialist run run_006_specialist_20261130

**Task:** `task_015_il36r_igdesign_cdr_redesign`. **Scientific state:** `completed_with_reported_limitations`.

This adds a repository run record of existing Agent-Scientist execution. No sequence generation, model inference or accepted platform job was repeated during packaging.

## Performed methods and results

The retained [original report](raw/original_report.md) gives the actual methods, sample counts, numerical results and scientific limitations. Its original assertions are retained as provenance; the qualified interpretation below controls the comparisons in this added package.

Candidate inventory: saved selected/evaluated panel only; complete source pools remain in raw artifacts where retained. Shortlist: retained original shortlist; eligibility follows the source report.

[Candidates](candidates.csv) · [Shortlist](shortlist.csv) · [Sequences](sequences.fasta) · [Metrics](metrics.csv) · [Original benchmark comparison](benchmark_comparison.csv)

## Earlier base runs versus this specialist record

Earlier packaged structural run uses Boltz2; current alternatives use ABB2/ABB3. The0.5210→0.4794 ABB2 gain is relative to the earlier specialist phase, not the historical base-agent Boltz2 run.

A controlled experiment with identical underlying model, budget, inputs, scoring and independent repeats was not recorded. A method or protocol difference cannot be attributed causally to specialist delegation.

## Matched antibody reference and published benchmark

REGIONAL gain only. No HCDR3, HCDR123 or whole-Fv gain under ABB2 or ABB3. Earlier negative conclusion referred to whole Fv.

Numerical example: **ABB2 HCDR2 scRMSD**, matched reference **0.5628** → candidate **0.3992 angstrom**, `B_new_igdesign_1`; lower is preferred. This is a matched antibody/control comparison, not a base-agent ablation or a published-benchmark superiority result.

[Base versus specialist record](base_vs_specialist.json) · [Qualified reference finding](matched_reference_finding.json)

## Provenance and availability

Original native session: `20261128_051909_472466`. Original run/ledger root is preserved in [run.json](run.json). The source package contains the original task/benchmark snapshots, run-specific code and scientific inputs, actual stage specifications, numerical evidence, tool records and timestamped observable activity.

Missing values remain null or explicitly unavailable. Scientific completion, negative outcomes and scope blockers are distinct. Model checkpoints and bulk upstream dependencies remain external and are indexed in the execution records. All local original paths are provenance locations, not requirements to interpret the packaged numeric tables.

## Original numerical report (retained text)

# Task15 alternatives phase — new workflows for Spesolimab anti-IL-36R CDR redesign

Phase: `alternatives_20261128T170632Z` · Task: `task_015_il36r_igdesign_cdr_redesign`
Lineage: sequential scientific extension of run `run_001_subagent_20261128T051639Z`. The prior five-file bundle and original ledger are preserved byte-for-byte; this phase owns its own ledger at `<phase>/.execution/ledger.sqlite3`.

## Why this phase exists
Prior work generated 202 IgDesign + 80 AntiBMPNN samples. Under the prior local ABB2 protocol every one of 12 evaluated candidates had a larger whole-Fv backbone deviation than the unmodified native reference (native 0.4611 Å; best prior candidate 0.5210 Å). The user requested researching and RUNNING alternative workflows rather than treating that negative as a reason to stop. This phase executes three genuinely distinct design arms and two matched predictor-specific evaluations against the exact experimental reference.

## Calculator qualification BEFORE any measurement
`src/code/calculator_checks.py` (result `research/calculator_checks.json`) ran two independent nontrivial tests:
- (a) known proper rigid rotation+translation of identical coordinates → framework Kabsch recovers the transform; all regional RMSD ≈ 1.3e-14 Å (zero, as required — correcting the erroneous expectation that a rigid-only transform should give nonzero RMSD).
- (b) perturb ONE held-out HCDR3 CA by a known vector |d| = 2.59615 Å with the fit framework untouched → observed HCDR3 RMSD 0.37472211926528437 Å, matching the analytic expectation |d|/√N = 0.37472211926528526 Å (N = 48 backbone atoms in HCDR3); framework fit RMSD < 1e-8 and the other CDRs ≈ 0.
- sequence/chain-role echo: VH119 / VL108 and native CDR identity PASS.
Tolerances were frozen in these checks before any native or candidate scoring. No gate was relaxed.

## Distinct executed design workflows
| ID | Hypothesis (meaningfully different) | draws | distinct | eligible→evaluated | seed/settings |
| --- | --- | --- | --- | --- | --- |
| DESIGN_A | Reuse existing pools with CORRECTED likelihood direction: IgDesign CE and AntiBMPNN masked NLL are lower-is-better; select low-CE/NLL distinct sequences with per-CDR diversity. Zero new generator draws — explicitly not new generation. | 0 | 16 | 16→16 | source pools: hcdr3/hcdr123_100, both antibmpnn result CSVs |
| DESIGN_B | NEW antigen-conditioned IgDesign inverse folding with changed sampling hypothesis: seed 101, 4 decoding orders × 6 MPNN × 1 LM (24 draws), temperature 0.8 (prior: seed 0, 10×10×1, 0.5). | 24 | 24 (HCDR3) | 5→5 | env igdesign, pinned HEAD 70431eef |
| DESIGN_C | Conservative restricted-mutation optimization: minimal single-CDR substitutions preserving native loop geometry. Labelled optimization, not de-novo recovery. | 0 | 1 | 1→1 | reuse pool sequences |

DESIGN_B's intended IL-36R epitope-restricted conditioning was genuinely BLOCKED: the pinned checkout lacks `igdesign.structure_utils.crop` (called at `pdb_antibody.py:221` for the custom crop branch). No source edit or gate relaxation was made; global antigen conditioning was used and the interface residues (R author 125–128, 164–165, 191–192) are retained as provenance. DESIGN_C produced only one eligible minimal variant — a valid sparse outcome, not a forced fill.

Counts are kept separate: source-pool rows 280; DESIGN_A reselected 16; DESIGN_B 24 draws / 24 distinct / 5 panel-eligible; DESIGN_C 1; panel 22 distinct candidates + native (24+1 ceiling respected); 22 candidates evaluated per predictor; zero native-passthrough designs.

## Matched experimental-reference structural evaluation
Both predictors used the SAME experimental reference (trimmed `complex_hlr_6u6u.pdb`, sha 0c41871e…a0, 6U6U Fv VH119/VL108), backbone N/Cα/C/O atoms, one Kabsch fit on VH+VL framework excluding VH CDRs and VL 24–34/50–56/89–97, each region measured in the common frame without refit, units Å. Native scored FIRST with a pre-frozen band (0.50 Å per CDR, 0.30 Å Fv) against each predictor's own released native row. Exact predicted-VH/VL sequence echo was asserted for every member. No predictor averaging; values are reported separately.

| Predictor | Native Fv (Å) | gate | best new candidate | candidate Fv (Å) |
| --- | --- | --- | --- | --- |
| ABB2 | 0.4611 | PASS | `B_new_igdesign_1` (DESIGN_B, new seed 101) | 0.4794 |
| ABB3 (onehot) | 0.6548 | PASS | `A_antibmpnn_hcdr3_sel4` (DESIGN_A, corrected NLL direction) | 0.6597 |

Full 23-member per-region tables are in `metrics.json` and `raw/abb2_alt_scrmsd.json` / `raw/abb3_alt_scrmsd.json`.

## Old / new / native comparison
- Prior native (ABB2, experimental reference): 0.4611 Å. Prior best candidate: 0.5210 Å — a valid negative, preserved unchanged.
- New best under ABB2: 0.4794 Å — **0.0416 Å closer than the prior best candidate**, and 0.0183 Å above native. Still not an improvement over the unmodified reference.
- Under ABB3 the best new candidate (0.6597 Å) is 0.0049 Å above its native control (0.6548 Å); the ABB3 ordering differs from ABB2, which is why no consensus score is reported.
- Conclusion: the new workflows produce a measurable improvement over the prior *candidate set* under ABB2, but **none of the 22 new designs improves on the native reference whole Fv** under either predictor. This negative is retained honestly; no search was repeated until a pass appeared.

## Scope and limitations
- Fv predictors do not evaluate antigen binding. No affinity, neutralization or functional activity was measured or inferred.
- Source-reported predictor rows (ABB2/ABB3/ABB3-LM/ESMFold) in `benchmark_comparison.csv` are reference context only; only ABB2 and ABB3 onehot were executed here against the matched experimental geometry. ABB3-LM (ProtT5) is unavailable (weights network-blocked); Boltz2 jobs remain accepted/unknown and were not resubmitted or cancelled.
- The prior ranking defect was a prose-ordering inconsistency in the earlier `report.md` §5; the prior `shortlist.csv` Fv column was strictly increasing. Prior bytes were not modified; the corrected direction (NLL lower-is-better) is applied in this phase only.
- Traceability: the EVAL_ABB2 ledger evidence hash refers to bytes superseded by a deterministic re-score after a predictor-label patch; the numeric values are unchanged, `metrics.json` uses the current authoritative file, and this deviation is recorded rather than concealed.

## Provenance
- Phase config: `config/frozen_settings.json` (sha 2710137003…); interface residues `src/inputs/il36r_interface.json`; calculator checks `research/calculator_checks.json`.
- Research leaves: antigen `sa-0-8ff5967c`, scout `sa-0-50122470`, benchmark `sa-1-8561210a`, workflow `sa-0-5c6610d6`, evidence preflight `sa-0-4c620e1e`; entry `sa-0-62304b1d`, coordinator `sa-0-63fc2ba3`.
- Raw outputs: `results/il36r_results/raw/` (design A/B/C, panel, ABB2/ABB3 metrics and PDB structures under `<phase>/raw/structures/`).
- Five new deliverables: `designed_sequences.fasta`, `shortlist.csv`, `metrics.json`, `benchmark_comparison.csv`, `report.md` (this directory).


## v3 corrections (this artifact only; original report.md bytes preserved)

- FRV-GATE-02: ABB3 `published_row` metadata label corrected in `raw/abb3_alt_scrmsd_v3.json`; the native gate used the correct ABB3 row; all candidate/control scores and gate are unchanged.
- FRV-TRACE-01: EVAL_ABB2 evidence hash referred to superseded bytes after a deterministic re-score; numeric values unchanged; versioned R1 artifact registered.
- FRV-REPORT-01: perturbation displacement is |d| = sqrt(1.5^2+2.0^2+0.7^2) = 2.59615 A (the frozen calculator_checks.json vector is authoritative).
- FRV-E2-01: numeric per-CDR AAR computed from preserved outputs: DESIGN_A best joint 25/28 = 0.8929 (reused-panel descriptive); DESIGN_B HCDR3 first draw 5/12 = 0.4167, best-of-24 9/12 = 0.7500 (one NEW 24-draw pool, NOT an independently executed 1-shot/best-of-100); DESIGN_C known-parent optimization (1 variant). Native AAR 1.0 is a control, not a designed winner. Protected framework/VL excluded from denominators.
- FRV-LEDGER-01: new phase ledger per `ledger_scope_amendment.json`; original completed ledger and bundle intact.


## Scoped E2 correction v2 (this file; earlier v3 report bytes frozen)

- Scope bug fixed: HCDR3-only designs scored ONLY over 12 editable HCDR3 positions; HCDR123 designs over 28 positions. Protected HCDR1/HCDR2 are excluded from HCDR3-only denominators (error example: A_igdesign_hcdr3_sel33 = 8/12 = 0.6667, not 24/28).
- DESIGN_A stratified, not pooled: best HCDR3-only 0.75 (A_igdesign_hcdr3_sel78); best HCDR123 0.7857 (A_igdesign_hcdr123_sel66).
- DESIGN_B (one NEW 24-draw HCDR3-only pool): first-of-24 0.4167, best-of-24 0.75; NOT an independently executed 1-shot/best-of-100.
- DESIGN_C declared HCDR3 mask, known-parent optimization; 0.8333.
- Full-CDR identity values are retained only in a clearly separate descriptive field flagged includes_protected_CDRs=true/not_a_recovery_metric. Native control AAR 1.0 is a separate baseline, not a designed winner.

