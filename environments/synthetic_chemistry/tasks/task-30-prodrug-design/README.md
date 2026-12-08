# Task 30 — Ester-prodrug design with release-kinetics reasoning

Folder identifier: `task-30-prodrug-design`. Domain: **Medicinal chemistry**. Authored 2026-12-08 under the synthetic-chemistry-paper-to-task process (diversified batch); numbering continues sequentially from task-15.

## Scientific problem

Ester prodrugs must balance stability (plasma), release rate (esterase), and driving force (self-immolative spacing); design heuristics are scattered.

## Main hypothesis

Steric/electronic tuning of the acyl group (hindered vs accessible ester) predicts a plausible stability/release ordering that matches literature-qualitative trends.

## Task objective

1. Identify the phenol/acid handle on a designated parent drug
2. Propose ≥3 ester prodrugs spanning steric classes
3. Reason release-kinetics ordering ( sterics, electronics, self-immolation)
4. Report the ordering with uncertainty, labeled untested

## Input specification

- Parent drug SMILES (supplied)
- Ester-class reference table
- Ordering rubric

## Expected outcomes

- Prodrug candidate table
- Kinetics-ordering rationale
- Uncertainty statement

## Measurable evaluation criteria

1. ≥3 prodrug SMILES parse; parent restored by hydrolysis check (RDKit reaction pattern)
2. Ordering rationale cites sterics/electronics/self-immolation
3. Ordering labeled as hypothesis, not measurement
4. No in-vivo claims

## Tool mapping

RDKit (AVAILABLE), hydrolysis-reaction pattern check (agent code, AVAILABLE); prodrug-kinetics model UNAVAILABLE.

Operations that no available tool can enact are explicitly marked UNAVAILABLE in the mapping above and must not be approximated or fabricated by the agent.

## Literature reference data

No experimental results are claimed or fabricated for this specification. Where the benchmark harness designates a reference paper, its quantitative data must be transcribed with source provenance (page/table/scheme) and held evaluator-only before the task is run blind. Until that step is completed, all model outputs are reported as predictions only and no literature-superiority claim is made.

## Known limitations

No hydrolysis-rate model; ordering is qualitative.

## Scoring

See [scoring.md](scoring.md) — four evaluation dimensions (hypothesis generation, workflow planning, workflow execution, outcome), each 0–10; overall = mean.
