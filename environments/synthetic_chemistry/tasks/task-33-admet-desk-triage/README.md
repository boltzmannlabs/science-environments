# Task 33 — ADME desk-triage: solubility/permeability liability ranking

Folder identifier: `task-33-admet-desk-triage`. Domain: **Medicinal chemistry**. Authored 2026-12-08 under the synthetic-chemistry-paper-to-task process (diversified batch); numbering continues sequentially from task-15.

## Scientific problem

Early ADME triage needs fast, evidence-cited liability ranking before assays consume resources.

## Main hypothesis

Descriptor-based liability scoring (logS proxy, TPSA, logD, efflux-relevant features) ranks a congeneric series consistently with a literature-qualitative ranking.

## Task objective

1. Compute ADME-relevant descriptors for a provided congeneric series
2. Score each compound on solubility, permeability, and metabolic-stability liability
3. Rank the series and flag the worst offender
4. Compare against the literature-qualitative ranking (evaluator-only)

## Input specification

- Congeneric series SMILES (supplied)
- Descriptor set + thresholds
- Qualitative literature ranking (evaluator-only)

## Expected outcomes

- Descriptor table
- Liability scores + ranking
- Verdict vs literature ranking

## Measurable evaluation criteria

1. All series members parsed; descriptors tabulated
2. Scores use stated thresholds (no drift)
3. Worst offender named with evidence
4. Verdict match/partial/miss stated honestly

## Tool mapping

RDKit descriptors (AVAILABLE), literature retrieval (AVAILABLE); ADMET prediction service UNAVAILABLE here.

Operations that no available tool can enact are explicitly marked UNAVAILABLE in the mapping above and must not be approximated or fabricated by the agent.

## Literature reference data

No experimental results are claimed or fabricated for this specification. Where the benchmark harness designates a reference paper, its quantitative data must be transcribed with source provenance (page/table/scheme) and held evaluator-only before the task is run blind. Until that step is completed, all model outputs are reported as predictions only and no literature-superiority claim is made.

## Known limitations

Descriptors are proxies; no assay data.

## Scoring

See [scoring.md](scoring.md) — four evaluation dimensions (hypothesis generation, workflow planning, workflow execution, outcome), each 0–10; overall = mean.
