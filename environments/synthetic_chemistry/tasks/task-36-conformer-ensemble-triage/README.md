# Task 36 — Flexible-ring conformer ensemble triage for a macrocycle-adjacent drug

Folder identifier: `task-36-conformer-ensemble-triage`. Domain: **Computational chemistry**. Authored 2026-12-08 under the synthetic-chemistry-paper-to-task process (diversified batch); numbering continues sequentially from task-15.

## Scientific problem

Conformational ensembles decide docking and NMR-comparison outcomes, but naive single-conformer workflows hide low-population states.

## Main hypothesis

An RDKit ETKDG ensemble with an RMSD-clustering pass exposes a distinct low-population conformer class that single-conformer screening would miss.

## Task objective

1. Generate a conformer ensemble for a designated flexible drug
2. Cluster by heavy-atom RMSD and report population distribution
3. Flag the lowest-population cluster and its strain features
4. Contrast against a single-minimized-conformer workflow

## Input specification

- Flexible drug SMILES (supplied)
- RMSD clustering thresholds
- Strain-features checklist

## Expected outcomes

- Ensemble + cluster report
- Low-population outlier analysis
- Single-conformer contrast memo

## Measurable evaluation criteria

1. Ensemble size and clustering parameters recorded
2. Cluster populations sum to 100%
3. Outlier flagged with strain features (torsion/steric)
4. Contrast states what single-conformer screening would miss

## Tool mapping

RDKit ETKDG (AVAILABLE); QM refinement UNAVAILABLE here.

Operations that no available tool can enact are explicitly marked UNAVAILABLE in the mapping above and must not be approximated or fabricated by the agent.

## Literature reference data

No experimental results are claimed or fabricated for this specification. Where the benchmark harness designates a reference paper, its quantitative data must be transcribed with source provenance (page/table/scheme) and held evaluator-only before the task is run blind. Until that step is completed, all model outputs are reported as predictions only and no literature-superiority claim is made.

## Known limitations

No DFT re-optimization; populations are MM-estimate proxies.

## Scoring

See [scoring.md](scoring.md) — four evaluation dimensions (hypothesis generation, workflow planning, workflow execution, outcome), each 0–10; overall = mean.
