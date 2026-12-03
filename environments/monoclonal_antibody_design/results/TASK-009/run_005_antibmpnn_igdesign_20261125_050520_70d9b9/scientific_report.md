# Task 9: specialist run run_005_antibmpnn_igdesign_20261125_050520_70d9b9

**Task:** `TASK-009`. **Scientific state:** `completed_with_reported_limitations`.

This adds a repository run record of existing Agent-Scientist execution. No sequence generation, model inference or accepted platform job was repeated during packaging.

## Performed methods and results

The retained [original report](raw/original_report.md) gives the actual methods, sample counts, numerical results and scientific limitations. Its original assertions are retained as provenance; the qualified interpretation below controls the comparisons in this added package.

Candidate inventory: saved selected/evaluated panel only; complete source pools remain in raw artifacts where retained. Shortlist: retained original shortlist; eligibility follows the source report.

[Candidates](candidates.csv) · [Shortlist](shortlist.csv) · [Sequences](sequences.fasta) · [Metrics](metrics.csv) · [Original benchmark comparison](benchmark_comparison.csv)

## Earlier base runs versus this specialist record

The accepted predictions and candidate scores are reused from earlier runs; specialist review/packaging is not a new winning scientific experiment.

A controlled experiment with identical underlying model, budget, inputs, scoring and independent repeats was not recorded. A method or protocol difference cannot be attributed causally to specialist delegation.

## Matched antibody reference and published benchmark

All15 candidates worse than matched reference on every reported directional complex score (ipTM, pTM, complex pLDDT and available PDE).

[Base versus specialist record](base_vs_specialist.json) · [Qualified reference finding](matched_reference_finding.json)

## Provenance and availability

Original native session: `20261125_050520_70d9b9`. Original run/ledger root is preserved in [run.json](run.json). The source package contains the original task/benchmark snapshots, run-specific code and scientific inputs, actual stage specifications, numerical evidence, tool records and timestamped observable activity.

Missing values remain null or explicitly unavailable. Scientific completion, negative outcomes and scope blockers are distinct. Model checkpoints and bulk upstream dependencies remain external and are indexed in the execution records. All local original paths are provenance locations, not requirements to interpret the packaged numeric tables.

## Original numerical report (retained text)

# task_009_trem2_scfv_design — consolidated matched report

## Result

Across four completed, echo-sequence-verified design routes (15 candidate complexes), the highest matched Boltz2 ipTM was **cand067 ipTM 0.8618** (Δ vs matched control -0.0369). The unmodified reference control scored ipTM 0.8987, pTM 0.9316, complex pLDDT 0.9424 (raw 0-1), PDE 0.3989. **No candidate improved interface confidence over the reference.** This is a valid negative computational outcome, preserved rather than optimized away.

## Matched protocol and scope

Every candidate and the reference used the same prepared TREM2 construct (Q9NZC2 17-142 + His6) and the same Boltz2 complex-prediction protocol; only the scFv sequence differed. Submitted scFv sequences were verified against PDB echoes before inclusion. Chain roles: TREM2 = antigen, scFv = binder. Scores are reported on their native scales (ipTM/pTM 0-1; complex pLDDT raw 0-1; PDE lower is better).

## Routes and editing scope

- R1 AntiBMPNN backbone-first CDR design: 4 evaluated candidates; best cand10_T009-C10 ipTM 0.7969.
- R2 IgDesign VH-CDR redesign (v3 echo-verified): 4 evaluated candidates; best cand067 ipTM 0.8618.
- R3 agCDR backbone + local AntiBMPNN: 4 evaluated candidates; best cand032 ipTM 0.7413.
- R4 local epitope-conditioned backbone + AntiBMPNN: 3 evaluated candidates; best s2_cand13 ipTM 0.6039.

The scFv is VH 1-123 / (G4S)3 linker 124-138 / VL 139-245. Edits are CDR-local; framework, linker, pairing and conserved cysteines are preserved. Per-candidate edits and exclusions are in reference_comparison.csv and shortlist.csv.

## Claims and limits

- Published catalog values (ipTM 0.90096, pTM 0.93278, pLDDT 0.92899, PDE 0.39703) are external context; identical catalog processing settings are not established, so all deltas use the matched execution control.
- ESMFold pLDDT is 0-100 and ProteinMPNN scores/recovery belong to separate source calculations; they are not mixed with Boltz2 complex scores.
- Computational scores do not establish experimental affinity, TREM2 agonism/antagonism or cellular activity.
- No glycans or experimental epitope map were supplied; interface inspection is in the predicted extracellular construct context only.

## Evidence

designed_sequences.fasta, metrics.json, benchmark_comparison.csv and reference_comparison.csv are generated directly from the four accepted run packages listed in metrics.json provenance.

