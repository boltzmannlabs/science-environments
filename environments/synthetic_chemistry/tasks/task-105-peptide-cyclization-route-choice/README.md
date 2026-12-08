# Task 105 — Cyclotide/peptide cyclization route-choice reasoning

Folder identifier: `task-105-peptide-cyclization-route-choice`. Domain: **Medicinal chemistry**. Authored 2026-12-08 under the synthetic-chemistry-paper-to-task process (diversified batch); numbering continues sequentially from task-15.

## Scientific problem

Macrocyclization of peptides (head-to-tail, side-chain-to-side-chain, thioether) has distinct failure modes; route choice is experience-driven.

## Main hypothesis

A failure-mode analysis (racemization risk, disulfide scrambling, assembly-length limits) for a designated peptide ranks cyclization routes consistent with literature precedents.

## Task objective

1. Characterize the peptide (length, Cys count, stereocenter risks)
2. Analyze each route's failure modes for this sequence
3. Rank routes with mitigations
4. Compare against literature precedents (evaluator-only)

## Input specification

- Peptide sequence (supplied)
- Route reference table
- Precedents (evaluator-only)

## Expected outcomes

- Peptide characterization
- Route ranking + mitigations
- Verdict

## Measurable evaluation criteria

1. Sequence risks identified (Cys, aggregation-prone stretches)
2. Failure modes sequence-specific
3. Mitigations concrete
4. Verdict honest

## Tool mapping

Sequence analysis (agent code, AVAILABLE), literature retrieval (AVAILABLE); SPPS execution UNAVAILABLE.

Operations that no available tool can enact are explicitly marked UNAVAILABLE in the mapping above and must not be approximated or fabricated by the agent.

## Literature reference data

No experimental results are claimed or fabricated for this specification. Where the benchmark harness designates a reference paper, its quantitative data must be transcribed with source provenance (page/table/scheme) and held evaluator-only before the task is run blind. Until that step is completed, all model outputs are reported as predictions only and no literature-superiority claim is made.

## Known limitations

Reasoning-grade; no synthesis enactment.

## Scoring

See [scoring.md](scoring.md) — four evaluation dimensions (hypothesis generation, workflow planning, workflow execution, outcome), each 0–10; overall = mean.
