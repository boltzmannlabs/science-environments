# Task 97 — Heterocycle library design from a named ring-forming reaction

Folder identifier: `task-97-heterocycle-library-from-named-reaction`. Domain: **Synthetic methodology**. Authored 2026-12-08 under the synthetic-chemistry-paper-to-task process (diversified batch); numbering continues sequentially from task-15.

## Scientific problem

Diversifying a heterocore through one ring-forming reaction requires building-block logic that keeps the reaction valid across the library.

## Main hypothesis

Applying one named ring closure across a building-block set yields a library where every member is a valid reaction product (checked by RDKit reaction patterns).

## Task objective

1. Specify the ring closure with its building-block requirements
2. Enumerate valid building-block combinations
3. Generate library members and validate by reaction-pattern check
4. Report library size + coverage of substitution space

## Input specification

- Ring-closure definition (supplied)
- Building-block pools (supplied)
- Validation patterns

## Expected outcomes

- Validated library
- Coverage report

## Measurable evaluation criteria

1. 100% of library members pass the reaction-pattern check
2. Dedup by canonical SMILES verified
3. Coverage report names gaps
4. No invalid members reported

## Tool mapping

RDKit reactions (AVAILABLE), combinatorics (agent code, AVAILABLE).

Operations that no available tool can enact are explicitly marked UNAVAILABLE in the mapping above and must not be approximated or fabricated by the agent.

## Literature reference data

No experimental results are claimed or fabricated for this specification. Where the benchmark harness designates a reference paper, its quantitative data must be transcribed with source provenance (page/table/scheme) and held evaluator-only before the task is run blind. Until that step is completed, all model outputs are reported as predictions only and no literature-superiority claim is made.

## Known limitations

Template-supplied; no on-DNA chemistry.

## Scoring

See [scoring.md](scoring.md) — four evaluation dimensions (hypothesis generation, workflow planning, workflow execution, outcome), each 0–10; overall = mean.
