# Task 22 — Asymmetric hydrogenation: ligand-family advice with enantioselectivity limits

Folder identifier: `task-22-asymmetric-hydrogenation-advice`. Domain: **Synthetic methodology**. Authored 2026-12-08 under the synthetic-chemistry-paper-to-task process (diversified batch); numbering continues sequentially from task-15.

## Scientific problem

Enantioselective hydrogenation advice requires substrate-class recognition (β-ketoester, imine, olefin) and ligand-family reasoning that condition tools do not encode.

## Main hypothesis

Agent-authored ligand-family advice for a designated prochiral reduction matches the literature catalyst family, while condition tools add only racemic-level options.

## Task objective

1. Classify the prochiral substrate class on a designated substrate
2. Recommend a catalyst family (ligand class, metal) with fit reasoning
3. Run condition_recommendation and contrast its output
4. State the enantioselectivity prediction limit explicitly

## Input specification

- Prochiral substrate SMILES (supplied)
- Ligand-family decision template
- Literature catalyst family (evaluator-only)

## Expected outcomes

- Substrate-class classification
- Catalyst-family recommendation
- Tool-output contrast memo

## Measurable evaluation criteria

1. Substrate class correctly identified (RDKit substructure check)
2. Recommendation names metal + ligand class + rationale
3. Tool contrast states what condition tool did/did not capture
4. No ee-value fabrication

## Tool mapping

condition_recommendation (AVAILABLE, no stereochemical semantics), RDKit (AVAILABLE); asymmetric-induction model UNAVAILABLE.

Operations that no available tool can enact are explicitly marked UNAVAILABLE in the mapping above and must not be approximated or fabricated by the agent.

## Literature reference data

No experimental results are claimed or fabricated for this specification. Where the benchmark harness designates a reference paper, its quantitative data must be transcribed with source provenance (page/table/scheme) and held evaluator-only before the task is run blind. Until that step is completed, all model outputs are reported as predictions only and no literature-superiority claim is made.

## Known limitations

Tools cannot predict ee or encode chiral-ligand matching; advice is reasoned.

## Scoring

See [scoring.md](scoring.md) — four evaluation dimensions (hypothesis generation, workflow planning, workflow execution, outcome), each 0–10; overall = mean.
