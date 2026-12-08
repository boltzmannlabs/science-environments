# Task 31 — Kinase selectivity advice: hinge-binder vs gatekeeper analysis

Folder identifier: `task-31-kinase-selectivity-advice`. Domain: **Medicinal chemistry**. Authored 2026-12-08 under the synthetic-chemistry-paper-to-task process (diversified batch); numbering continues sequentially from task-15.

## Scientific problem

Selectivity between kinases hinges on gatekeeper size, DFG conformation, and solvent-front exposure; advisors rarely structure this reasoning.

## Main hypothesis

Gatekeeper-volume comparison across a designated kinase panel predicts the selectivity cliff for a hinge-binding chemotype.

## Task objective

1. Map the hinge-binding motif of a designated inhibitor
2. Compare gatekeeper/solvent-front residues across ≥4 kinases (literature-sourced)
3. Predict the selectivity-favorable and -cliff kinases
4. Write advice with explicit residue-level evidence

## Input specification

- Inhibitor SMILES (supplied)
- Kinase panel list
- Residue-lookup protocol
- Gatekeeper tables (evaluator-only reference)

## Expected outcomes

- Motif map
- Panel comparison table
- Selectivity prediction + advice memo

## Measurable evaluation criteria

1. Hinge motif identified by SMARTS (RDKit)
2. Panel comparison covers ≥4 kinases with residue evidence
3. Prediction names both favored and cliff kinases
4. Evidence traceable to cited sources

## Tool mapping

RDKit (AVAILABLE), literature retrieval (AVAILABLE); kinase-structure tools UNAVAILABLE here.

Operations that no available tool can enact are explicitly marked UNAVAILABLE in the mapping above and must not be approximated or fabricated by the agent.

## Literature reference data

No experimental results are claimed or fabricated for this specification. Where the benchmark harness designates a reference paper, its quantitative data must be transcribed with source provenance (page/table/scheme) and held evaluator-only before the task is run blind. Until that step is completed, all model outputs are reported as predictions only and no literature-superiority claim is made.

## Known limitations

No structure-based docking; residue data must be cited, not recalled without source.

## Scoring

See [scoring.md](scoring.md) — four evaluation dimensions (hypothesis generation, workflow planning, workflow execution, outcome), each 0–10; overall = mean.
