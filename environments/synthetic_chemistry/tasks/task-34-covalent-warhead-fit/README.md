# Task 34 — Covalent inhibitor warhead-fit analysis for a cysteine target

Folder identifier: `task-34-covalent-warhead-fit`. Domain: **Medicinal chemistry**. Authored 2026-12-08 under the synthetic-chemistry-paper-to-task process (diversified batch); numbering continues sequentially from task-15.

## Scientific problem

Acrylamide warheads differ in electrophilicity and selectivity; fit to the target cysteine environment decides success, yet analysis is informal.

## Main hypothesis

An environment analysis (cysteine accessibility, nearby residues, warhead sterics) plus impurity-tool checks on the warhead predicts a plausible reactivity profile.

## Task objective

1. Locate the target cysteine environment on a designated structure
2. Score warhead electrophilicity class vs literature ranges
3. Run impurity_prediction on the warhead-bearing substrate where applicable
4. Write a fit assessment with off-target flags

## Input specification

- Target-site structure (supplied)
- Warhead reference table
- Impurity tool access
- Cysteine-environment protocol

## Expected outcomes

- Environment analysis
- Electrophilicity class assignment
- Fit assessment + off-target flags

## Measurable evaluation criteria

1. Cysteine environment characterized (SMARTS + residue context)
2. Electrophilicity class cited to a source range
3. Off-target flags cover at least 2 glutathione/reactivity classes
4. No reactivity-rate fabrication

## Tool mapping

RDKit (AVAILABLE), impurity_prediction (AVAILABLE), literature retrieval (AVAILABLE); warhead-reactivity model UNAVAILABLE.

Operations that no available tool can enact are explicitly marked UNAVAILABLE in the mapping above and must not be approximated or fabricated by the agent.

## Literature reference data

No experimental results are claimed or fabricated for this specification. Where the benchmark harness designates a reference paper, its quantitative data must be transcribed with source provenance (page/table/scheme) and held evaluator-only before the task is run blind. Until that step is completed, all model outputs are reported as predictions only and no literature-superiority claim is made.

## Known limitations

No kinetic reactivity data; classes are literature-banded.

## Scoring

See [scoring.md](scoring.md) — four evaluation dimensions (hypothesis generation, workflow planning, workflow execution, outcome), each 0–10; overall = mean.
