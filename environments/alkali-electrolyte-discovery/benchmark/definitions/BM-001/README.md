# BM-001 — Reference-run comparison (alkali-metal battery electrolyte discovery)

Use the source investigation's own frozen screen and QC validation as the comparison reference. The reference run is archived under `results/TASK-001/RUN-20261214-001/`.

## Evaluation protocol

1. Align by molecule_id; verify identity and eligibility before compound-level comparisons.
2. Compare frozen screen counts against the reported screen_counts.json. State denominators explicitly.
3. Compare QC-validated ΔHf values against the QC records; report the method label (CCSD(T)/cc-pVDZ atomization route, G4MP2 substitute).
4. Report ML surrogate metrics, labeled as ML predictions, separately from frozen screen results.
5. Report evidence completeness per shortlistable candidate with explicit dimension absence.
6. Keep source-task observations, reference-run observations, and archived metadata attributable to their sources.

## Metrics

- **screening_coverage**: structural-valid molecules / total structural-valid molecules.
- **primary_screen_pass_rate**: passers / structural-valid molecules.
- **validated_pass_rate**: QC-validated passers / primary-screen passers.
- **evidence_completeness**: mean over shortlistable candidates of evidence dimensions present / 5.

## Acceptance criteria

- Every molecule_id in the structural-valid pool must have a disposition.
- Every reported count must state its denominator.
- ML predictions must be labeled ML-predicted and must not enter the frozen screen.
- QC validation values must be labeled CCSD(T)/cc-pVDZ, not G4MP2.
- Evidence-completeness claims must state which dimensions are present and absent.

## Interpretation

A high screening_coverage or primary_screen_pass_rate does not imply agreement with high-accuracy validation. Coverage metrics describe which records are evaluable; evidence-completeness metrics describe which capabilities are present per candidate. ML-predicted values carry the validated-model MAE and must be treated as informational, not decisive. QC-validated ΔHf carries the benchmark MAE (systematic, disclosed) and must not be treated as experimental.

See the [reference-run benchmark review](../../../results/TASK-001/RUN-20261214-001/benchmark-review.md).
