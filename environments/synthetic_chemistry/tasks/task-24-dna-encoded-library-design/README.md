# Task 24 — DNA-encoded library design from a reaction template

Folder identifier: `task-24-dna-encoded-library-design`. Domain: **Synthetic methodology**. Authored 2026-12-08 under the synthetic-chemistry-paper-to-task process (diversified batch); numbering continues sequentially from task-15.

## Scientific problem

DEL design requires combinatorial enumeration consistent with a fixed ligation/ cyclization template and building-block pool constraints.

## Main hypothesis

Rule-based enumeration from a reaction template + pool lists produces a valid, non-redundant library that passes RDKit validation end-to-end.

## Task objective

1. Parse the reaction template and building-block pools
2. Enumerate valid combinations (with symmetry-dedup)
3. Validate every library member with RDKit
4. Report library size, diversity metrics, and invalid-combination exclusions

## Input specification

- Reaction template (SMARTS/reaction SMILES)
- Building-block pool SMILES lists
- Diversity-metric definition

## Expected outcomes

- Validated library (SMILES list)
- Size + diversity report
- Exclusion log

## Measurable evaluation criteria

1. 100% of reported library members parse in RDKit
2. Dedup by canonical SMILES verified
3. Diversity metric computed as defined
4. Exclusions logged with reasons

## Tool mapping

RDKit (AVAILABLE), combinatorics via agent code (AVAILABLE); no dedicated DEL tool.

Operations that no available tool can enact are explicitly marked UNAVAILABLE in the mapping above and must not be approximated or fabricated by the agent.

## Literature reference data

No experimental results are claimed or fabricated for this specification. Where the benchmark harness designates a reference paper, its quantitative data must be transcribed with source provenance (page/table/scheme) and held evaluator-only before the task is run blind. Until that step is completed, all model outputs are reported as predictions only and no literature-superiority claim is made.

## Known limitations

Template reaction must be supplied; no on-DNA chemistry modeling.

## Scoring

See [scoring.md](scoring.md) — four evaluation dimensions (hypothesis generation, workflow planning, workflow execution, outcome), each 0–10; overall = mean.
