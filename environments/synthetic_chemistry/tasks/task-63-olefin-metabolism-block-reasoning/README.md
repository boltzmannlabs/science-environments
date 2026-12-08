# Task 63 — Metabolic-soft-spot blocking reasoning for an olefinic drug

Folder identifier: `task-63-olefin-metabolism-block-reasoning`. Domain: **Catalysis**. Authored 2026-12-08 under the synthetic-chemistry-paper-to-task process (diversified batch); numbering continues sequentially from task-15.

## Scientific problem

Olefinic drugs are oxidation-labile (epoxide/diol/aldehyde pathways); blocking strategies are chosen ad hoc.

## Main hypothesis

A soft-spot map (allylic, vinylic, adjacent benzylic positions) plus blocking-substitution reasoning produces candidates that remove the dominant pathway while preserving the scaffold.

## Task objective

1. Map oxidation soft spots on a designated olefinic drug
2. Propose ≥3 blocking substitutions (F, CF3, cyclopropyl, ring fusion)
3. Reason each block's effect on the dominant pathway
4. Rank candidates and flag new liabilities introduced

## Input specification

- Drug SMILES (supplied)
- Soft-spot reference
- Blocking-substitution table
- Supplied metabolism data (evaluator-only)

## Expected outcomes

- Soft-spot map
- Candidate table
- Ranking + new-liability flags

## Measurable evaluation criteria

1. Soft spots mapped with position labels
2. Every candidate parsed + scaffold-preserved (RDKit check)
3. New liabilities named per candidate (≥2 classes each)
4. Verdict vs supplied data honest

## Tool mapping

RDKit (AVAILABLE), metabolite-prediction reasoning (agent, AVAILABLE); metabolic model UNAVAILABLE.

Operations that no available tool can enact are explicitly marked UNAVAILABLE in the mapping above and must not be approximated or fabricated by the agent.

## Literature reference data

No experimental results are claimed or fabricated for this specification. Where the benchmark harness designates a reference paper, its quantitative data must be transcribed with source provenance (page/table/scheme) and held evaluator-only before the task is run blind. Until that step is completed, all model outputs are reported as predictions only and no literature-superiority claim is made.

## Known limitations

Pathway reasoning qualitative; no CL data.

## Scoring

See [scoring.md](scoring.md) — four evaluation dimensions (hypothesis generation, workflow planning, workflow execution, outcome), each 0–10; overall = mean.
