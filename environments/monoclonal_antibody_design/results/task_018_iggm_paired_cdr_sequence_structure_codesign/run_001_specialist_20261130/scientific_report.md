# Task 18: specialist run run_001_specialist_20261130

**Task:** `task_018_iggm_paired_cdr_sequence_structure_codesign`. **Scientific state:** `completed_negative_all_candidates_ineligible`.

This adds a repository run record of existing Agent-Scientist execution. No sequence generation, model inference or accepted platform job was repeated during packaging.

## Performed methods and results

The retained [original report](raw/original_report.md) gives the actual methods, sample counts, numerical results and scientific limitations. Its original assertions are retained as provenance; the qualified interpretation below controls the comparisons in this added package.

Candidate inventory: original candidate table. Shortlist: retained original shortlist; eligibility follows the source report.

[Candidates](candidates.csv) · [Shortlist](shortlist.csv) · [Sequences](sequences.fasta) · [Metrics](metrics.csv) · [Original benchmark comparison](benchmark_comparison.csv)

## Earlier base runs versus this specialist record

No earlier structured run explicitly marked use_subagent=false is present in either supplied checkout. Published context is separate; no missing base score is fabricated.

A controlled experiment with identical underlying model, budget, inputs, scoring and independent repeats was not recorded. A method or protocol difference cannot be attributed causally to specialist delegation.

## Matched antibody reference and published benchmark

All10 candidates fail native-CDR-length eligibility; single-case numbers cannot establish a win over IgGM population aggregates.

[Base versus specialist record](base_vs_specialist.json) · [Qualified reference finding](matched_reference_finding.json)

## Provenance and availability

Original native session: `20261128_052016_87d8b1`. Original run/ledger root is preserved in [run.json](run.json). The source package contains the original task/benchmark snapshots, run-specific code and scientific inputs, actual stage specifications, numerical evidence, tool records and timestamped observable activity.

Missing values remain null or explicitly unavailable. Scientific completion, negative outcomes and scope blockers are distinct. Model checkpoints and bulk upstream dependencies remain external and are indexed in the execution records. All local original paths are provenance locations, not requirements to interpret the packaged numeric tables.

## Original numerical report (retained text)

# Task 018 — VISTA / SNS-101 Six-CDR Sequence/Structure Reconstruction

Run ID: `run_001_subagent_20261128T051639Z`
Task: `task_018_iggm_paired_cdr_sequence_structure_codesign`

## Scope and inputs

- Reference: PDB 8TBQ, human VISTA extracellular domain in complex with SNS-101 Fab, author chains H (heavy), L (light), P (antigen). The deposited triple Asn→Gln construct substitutions and resolved NAG glycans are traceable to the RCSB entry; the polymer-only cleaned coordinate file used for generation omits glycans, which is declared here as a construct limitation.
- Editable scope: IMGT H1/H2/H3/L1/L2/L3 with native CDR sequences SGFTFD (6), EWVSYISSDADTI (13), CAREAGGVLGRVDFQHW (17), SQDI (4), PKLLIYD (7), FTISSLQPE (9). All framework residues, chain pairing and native loop lengths are protected.
- Epitope: VISTA residues within 4.5 Å of native CDR heavy atoms, mapped to antigen-chain-A indices 54, 55, 56, 61, 62, 63, 64, 66, 78, 84, 123, 124, 125, 127 (author P residues 86, 87, 88, 93, 94, 95, 96, 98, 110, 116, 155, 156, 157, 159).
- Generation inputs withhold native CDR identities and all native antibody coordinates: masked paired VH/VL FASTA plus antigen-only coordinates, epitope list and framework sequences.
- Frozen inputs and hashes are recorded in `run.json` and `src/.../inputs/`. The pinned task definition and the science-environments benchmark reference SHA-256 values match `input_pins.json`. A separate benchmark-folder copy of `reference.md` has a different hash and wording but identical Table 2 numbers; the pinned copy is authoritative, and this difference is recorded rather than called "no drift".

## Methods performed

Two scientifically distinct branches were executed under matched sampling settings (five fixed seeds, 10 steps, temperature 1, chunk size 32, one sample per seed):

- WF-A (plain arm): local IgGM six-CDR sequence/structure co-design from the masked framework and antigen-only 8TBQ VISTA. Repository revision `06abc563b3fc8c7ea020543add16b69b6f8a1c8d` with a run-local explicit-seed shim (the stock revision reseeds from wall-clock time); checkpoint hashes are in `run.json`.
- WF-B (separate framework-prior track): the same IgGM model and inputs initialized with reference H/L framework backbone frames whose CDR frames are displaced, testing a distinct structural-prior hypothesis. This is not an AF3-initialized arm and is not pooled with WF-A.

Both branches share the same preparation stage by scientific identity (identical input hashes, masks, antigen, epitope, checkpoint and settings). Heavy generation used the shared GPU lock and warm task-root checkpoints; a transient OOM on WF-A seed 20261129 was repaired by re-running that seed with chunk_size 16 (documented resource-only deviation; sampling settings, model, inputs, seed and outputs are otherwise unchanged), and a checkpoint-download attempt was repaired by reusing verified checkpoint bytes.

## Prospective ranking

The selection rule was frozen in `shortlist_rule.json` before any native sequence or coordinate was unblinded: E6 eligibility, then E3 epitope heavy-atom contact count descending, E4 clash count ascending, E5 backbone geometry violations ascending, then stable candidate ID. Native CDR identities, native antibody coordinates, reference AAR/RMSD, paper Table 2 values and retrospective oracle results were forbidden at ranking time. `shortlist.csv` records the resulting ranks and the frozen rule. Retrospective per-CDR oracle upper bounds, if reported, are explicitly not prospectively achievable and never used to redo ranking.

## Endpoints and controls

E1 per-CDR amino-acid recovery on the frozen IMGT masks; E2 per-CDR backbone RMSD after Kabsch superposition on paired H/L framework atoms with no per-loop refit; E3 epitope contacts; E4 antigen clashes under a 2.0 Å heavy-atom cutoff; E5 coarse backbone bond-geometry violations; E6 binary scope gate (zero framework edits, native CDR lengths, pair identity). IgGM emits N/CA/C but no O atoms, so E2 uses the common N/CA/C triple — a recorded deviation from the declared N/CA/C/O rule. E1 uses frozen-mask positional correspondence; length-changing designs are flagged by E6 rather than silently scored as compliant. Executed controls are in `raw/scoring/controls.json`: native identity (AAR 1.0; per-CDR RMSD ~1e-14 Å), a fixed-seed scrambled-CDR negative (per-CDR AAR 0.00–0.33), and matched-input byte checks. The implemented E3/E5/E6 are reduced descriptors: E3 reports epitope contact count without native-contact retention, E5 reports aggregated backbone bond lengths without angles or per-CDR breakdown, and E6 checks framework edits and CDR length but not disulfide or pair-identity geometry; these limitations apply to every reported value.

## Comparison scope

Computed 8TBQ single-case measurements in `metrics.csv` and `benchmark_comparison.csv` are kept in separately scoped records from the source-reported IgGM ICLR 2025 Table 2 SAb-2023H2-Ab population aggregates. The n=1 case with five repeated draws is descriptive, not a reproduction of the 60-antibody test set or a significance test. Held-out status remains unverified: the structure was released after the source test window, but related pre-2023 templates and a public SNS-101 sequence disclosure exist. Sequence and structural recovery do not establish the pH-selective binding behavior reported for SNS-101.

## Artifacts

- `run.json` — scientific configuration, input identities, tools, parameters and artifact links.
- `candidates.csv`, `shortlist.csv`, `sequences.fasta`, `metrics.csv`, `benchmark_comparison.csv`.
- `structures/` — generated candidate models; `raw/` — native scoring outputs and controls.
- `src/task_018_iggm_paired_cdr_sequence_structure_codesign/<run_id>/` — workflow, code, prepared inputs, research records and execution logs.

## Computed findings (10 candidates; 5 per branch)

| Endpoint | WF-A mean (min–max) | WF-B mean (min–max) | Notes |
|---|---|---|---|
| E1 AAR (all CDR positions pooled here only for summary) | (0.2857, 0.0, 0.8333) | (0.3072, 0.0, 1.0) | n=5 per branch; per-CDR values in metrics.csv |
| E2 per-CDR RMSD, Å | (13.4307, 2.884, 44.412) | (12.5383, 1.821, 27.25) | n=5 per branch; per-CDR values in metrics.csv |
| E3 epitope heavy-atom pairs | (137.6, 38.0, 198.0) | (51.2, 3.0, 147.0) | n=5 per branch; per-CDR values in metrics.csv |
| E4 clashes <2 Å | (4.6, 1.0, 9.0) | (3.2, 0.0, 11.0) | n=5 per branch; per-CDR values in metrics.csv |
| E5 bond violations | (0.0, 0.0, 0.0) | (0.0, 0.0, 0.0) | n=5 per branch; per-CDR values in metrics.csv |

All ten candidates failed E6 native-CDR-length compliance (framework edits = 0 in all cases). No candidate is promoted as a native-length-compliant reconstruction; this is a genuine negative result for the tested generator/configuration, not a bookkeeping closure. WF-B framework-prior seeds 20261130/31 achieved markedly lower framework-fit RMSD (~2.2–2.4 Å) than the plain arm, but still failed the length gate. Per-CDR AAR/RMSD values and the retrospective oracle upper bounds are in metrics.csv and benchmark_comparison.csv; no ranking was redone after unblinding.

## Bookkeeping status

The authoritative execution ledger is the versioned reconciliation ledger at `../run_001_subagent_20261128T051639Z_ledger_v2/.execution/ledger.sqlite3`. It records all five research returns, 64 decided findings, 13 validated stages (10 generation, 2 scoring, 1 packaging) and a GENUINE NEW post-validation independent review `check-complete` returns `complete=true` with plan SHA-256 `159b562d71f70796a1f15acaca094d2995ff19ebe0c33b3c324e74cbedf1afa7` and results SHA-256 `33a16ee6c517d93c6f8507af87a29d0fbe5a7dbdbe170e2f9901ecf65428cf4a`. The earlier ledger in the main run root retains the historical blocked-stage attempt for audit and is not the authoritative completion state.

The older Task 18 `run_002` under MONOCLONAL_SUBAGENT targeted a different case (8FSJ) and was used only as code/method precedent; no 8FSJ result is counted in this 8TBQ run.

