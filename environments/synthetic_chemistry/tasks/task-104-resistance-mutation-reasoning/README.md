# Task 104 — Resistance-mutation liability reasoning for an antiviral/kinase candidate

Folder identifier: `task-104-resistance-mutation-reasoning`. Domain: **Medicinal chemistry**. Authored 2026-12-08 under the synthetic-chemistry-paper-to-task process (diversified batch); numbering continues sequentially from task-15.

## Scientific problem

Resistance liabilities of candidates are judged without structured mutation-landscape reasoning, especially for combination strategies.

## Main hypothesis

A mutation-landscape analysis (supplied sensitivity shifts per mutation, structural position of each mutated residue) predicts the resistance profile of a candidate set consistent with supplied clinical/post-marketing data.

## Task objective

1. Parse supplied mutation sensitivity data
2. Map mutated residues onto the target structure description
3. Reason combination-coverage implications
4. Report liability ranking + verdict vs supplied data (evaluator-only)

## Input specification

- Mutation dataset (supplied)
- Target structure description (supplied)
- Supplied clinical data (evaluator-only)

## Expected outcomes

- Mutation analysis
- Liability ranking
- Verdict

## Measurable evaluation criteria

1. Every mutation analyzed with its shift
2. Position mapping cites the structure description
3. Combination reasoning specific
4. Verdict honest

## Tool mapping

RDKit for ligand context (AVAILABLE), reasoning templates (AVAILABLE); structural biology UNAVAILABLE.

Operations that no available tool can enact are explicitly marked UNAVAILABLE in the mapping above and must not be approximated or fabricated by the agent.

## Literature reference data

No experimental results are claimed or fabricated for this specification. Where the benchmark harness designates a reference paper, its quantitative data must be transcribed with source provenance (page/table/scheme) and held evaluator-only before the task is run blind. Until that step is completed, all model outputs are reported as predictions only and no literature-superiority claim is made.

## Known limitations

Reasoning-grade; no dynamics.

## Scoring

See [scoring.md](scoring.md) — four evaluation dimensions (hypothesis generation, workflow planning, workflow execution, outcome), each 0–10; overall = mean.
