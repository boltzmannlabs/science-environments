# BM-001 — Retrospective comparison with the imidazole crop-protection study

Use the [published paper](https://doi.org/10.3390/molecules31183166) and [Table S1 supplement](https://www.mdpi.com/article/10.3390/molecules31183166/s1) as literature reference data. The paper presents computational predictions and proposes future bioassays.

## Evaluation protocol

1. Align by Table S1 ID and verify identity and eligibility before making compound-level comparisons.
2. Compare physicochemical cutoff outcomes on shared IDs. Document cLogP implementation differences when comparing calculated values.
3. Compare activity and environmental results only when the species, endpoint, exposure duration, units, and evidence status permit. Report the denominator and separate predictions outside applicability domain from negative predictions.
4. Compare published nominations with independently supported decisions. Discuss pose validation and target coverage by protocol. Report docking scores in their original protocols and units.
5. Keep published predictions, reference-run observations, and archived historical comparisons attributable to their sources.

## Metrics

- **identity_coverage**: source IDs accounted for out of the 32 Table S1 IDs.
- **physicochemical_screen_agreement**: count of comparable compound IDs with matching cutoff outcomes.
- **endpoint_coverage**: supported predictions over eligible IDs per endpoint.
- **nomination_agreement**: shared IDs between published nominations and supported independent efficacy priorities.

## Acceptance criteria

- Every Table S1 ID must have a disposition (retained neutral, ionic, unresolved, or excluded) before compound-level comparisons.
- Every reported cutoff comparison must state the number of comparable IDs in the denominator.
- Activity and environmental comparisons must be marked comparable only when species, endpoint, duration, units, and evidence status match.
- No shared nomination is accepted unless the independent efficacy gate supports it.
- Docking comparisons must report the original protocol, units, and control validation status for each target.
- A review result is accepted when it reports identity, screen, efficacy, environmental, and docking comparisons with their sources and applicability limits; no experimental efficacy or safety claim is accepted from this benchmark.

## Interpretation

A high score on one metric does not imply agreement on another: identity coverage and endpoint coverage measure completeness, while screen and nomination agreement measure concordance. Coverage metrics describe which records are evaluable, not whether predictions are correct; agreement metrics must be read together with denominators and applicability-domain caveats. A zero nomination-agreement score means the independent gates did not support any published efficacy nomination; it does not invalidate the published predictions. Docking results are interpreted within their recorded protocols and controls, and differences in docking engines or pocket definitions preclude direct score comparison.

See the [reference-run benchmark review](../../../results/TASK-001/RUN-20261126-001/benchmark-review.md) and [structured evaluation record](../../../results/TASK-001/RUN-20261126-001/evaluation.json).
