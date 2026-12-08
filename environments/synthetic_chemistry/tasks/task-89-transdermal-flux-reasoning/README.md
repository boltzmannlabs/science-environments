# Task 89 — Transdermal patch flux-feasibility reasoning

Folder identifier: `task-89-transdermal-flux-reasoning`. Domain: **Formulation**. Authored 2026-12-08 under the synthetic-chemistry-paper-to-task process (diversified batch); numbering continues sequentially from task-15.

## Scientific problem

Transdermal feasibility couples flux margins (potency/dose vs skin permeability), reservoir design, and irritancy; triage is under-documented.

## Main hypothesis

A flux-margin analysis (potency class, required flux vs cited permeability ranges, formulation class) for a designated candidate predicts feasibility consistent with marketed/unmarketed precedent.

## Task objective

1. Compute required-flux class from potency + dose
2. Compare against cited skin-permeability ranges
3. Reason formulation-class options (matrix/reservoir/enhancement)
4. Report feasibility verdict with precedent comparison (evaluator-only)

## Input specification

- Candidate SMILES + potency (supplied)
- Permeability reference ranges (cited)
- Formulation-class template
- Precedents (evaluator-only)

## Expected outcomes

- Flux computation
- Formulation options
- Feasibility verdict

## Measurable evaluation criteria

1. Required flux computed from supplied numbers
2. Comparison uses cited ranges with sources
3. Options reasoned per class
4. Verdict honest

## Tool mapping

RDKit (AVAILABLE), agent-side calculations (AVAILABLE), literature retrieval (AVAILABLE); permeation simulation UNAVAILABLE.

Operations that no available tool can enact are explicitly marked UNAVAILABLE in the mapping above and must not be approximated or fabricated by the agent.

## Literature reference data

No experimental results are claimed or fabricated for this specification. Where the benchmark harness designates a reference paper, its quantitative data must be transcribed with source provenance (page/table/scheme) and held evaluator-only before the task is run blind. Until that step is completed, all model outputs are reported as predictions only and no literature-superiority claim is made.

## Known limitations

Ranges are literature bands, not measurements.

## Scoring

See [scoring.md](scoring.md) — four evaluation dimensions (hypothesis generation, workflow planning, workflow execution, outcome), each 0–10; overall = mean.
