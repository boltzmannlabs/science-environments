# Task 101 — SAR gap-map completion analysis for a congeneric series

Folder identifier: `task-101-snapshot-saar-gap-map`. Domain: **Synthetic methodology**. Authored 2026-12-08 under the synthetic-chemistry-paper-to-task process (diversified batch); numbering continues sequentially from task-15.

## Scientific problem

Med-chem teams under-explore positions with weak early data; systematic gap mapping is rare.

## Main hypothesis

A position-level data-coverage analysis of a supplied SAR table identifies the least-explored positions, and proposed gap analogues address them.

## Task objective

1. Build a position × substituent coverage matrix from the SAR table
2. Identify coverage gaps and high-value positions
3. Propose gap-filling analogues (valid SMILES)
4. Rank proposals by expected information gain

## Input specification

- SAR table (supplied)
- Coverage-matrix protocol
- Analogue proposal template

## Expected outcomes

- Coverage matrix
- Gap list
- Analogue proposals + ranking

## Measurable evaluation criteria

1. Matrix built from 100% of table rows
2. Gaps cited by position/substituent class
3. Proposals valid + target the gaps
4. Information-gain reasoning stated

## Tool mapping

RDKit (AVAILABLE), agent-side analysis (AVAILABLE).

Operations that no available tool can enact are explicitly marked UNAVAILABLE in the mapping above and must not be approximated or fabricated by the agent.

## Literature reference data

No experimental results are claimed or fabricated for this specification. Where the benchmark harness designates a reference paper, its quantitative data must be transcribed with source provenance (page/table/scheme) and held evaluator-only before the task is run blind. Until that step is completed, all model outputs are reported as predictions only and no literature-superiority claim is made.

## Known limitations

Information gain is qualitative.

## Scoring

See [scoring.md](scoring.md) — four evaluation dimensions (hypothesis generation, workflow planning, workflow execution, outcome), each 0–10; overall = mean.
