# Task 54 — Spectral-similarity triage for a batch-fingerprint dataset

Folder identifier: `task-54-spectral-similarity-triage`. Domain: **Analytical chemistry**. Authored 2026-12-08 under the synthetic-chemistry-paper-to-task process (diversified batch); numbering continues sequentially from task-15.

## Scientific problem

Batch spectral fingerprints (IR/Raman/UV) contain deviation signals that naive thresholding misses.

## Main hypothesis

A similarity-triage pipeline (preprocessing + nearest-batch comparison + deviation localization) on a supplied fingerprint dataset ranks out-of-spec batches above the supplied gold list.

## Task objective

1. Preprocess supplied spectral fingerprints (documented steps)
2. Compute batch-to-reference similarities
3. Localize deviation regions (band/wavelength level)
4. Rank batches and compare against the supplied gold list (evaluator-only)

## Input specification

- Spectral fingerprint dataset (supplied)
- Preprocessing protocol
- Gold list (evaluator-only)

## Expected outcomes

- Similarity matrix summary
- Deviation localization
- Batch ranking + verdict

## Measurable evaluation criteria

1. All batches processed; preprocessing documented
2. Similarities computed reproducibly
3. Deviations localized to bands (not just scores)
4. Verdict honest

## Tool mapping

Agent-side numerical code (AVAILABLE); chemometrics library claims limited to what is installed.

Operations that no available tool can enact are explicitly marked UNAVAILABLE in the mapping above and must not be approximated or fabricated by the agent.

## Literature reference data

No experimental results are claimed or fabricated for this specification. Where the benchmark harness designates a reference paper, its quantitative data must be transcribed with source provenance (page/table/scheme) and held evaluator-only before the task is run blind. Until that step is completed, all model outputs are reported as predictions only and no literature-superiority claim is made.

## Known limitations

No vendor chemometrics platform; results indicative.

## Scoring

See [scoring.md](scoring.md) — four evaluation dimensions (hypothesis generation, workflow planning, workflow execution, outcome), each 0–10; overall = mean.
