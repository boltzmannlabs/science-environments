# Task 29 — Carboxylic-acid bioisostere replacement for a CNS-poor acid

Folder identifier: `task-29-bioisostere-swap`. Domain: **Medicinal chemistry**. Authored 2026-12-08 under the synthetic-chemistry-paper-to-task process (diversified batch); numbering continues sequentially from task-15.

## Scientific problem

Acidic groups cripple CNS penetration; bioisostere swaps (tetrazole, acylsulfonamide, oxadiazolone, ester prodrug) trade pKa, lipophilicity, and metabolism differently.

## Main hypothesis

A tetrazole/oxadiazolone swap on a designated acid lowers computed acidic character while preserving the H-bond acceptor pattern, per RDKit-computable descriptors.

## Task objective

1. Identify the acid group and its environment on a designated substrate
2. Propose ≥3 bioisostere candidates with structures
3. Compute descriptor deltas (logP, polar surface area, formal charge capacity)
4. Compare against CNS-MPO-style criteria and rank

## Input specification

- Acid-containing lead SMILES (supplied)
- Bioisostere candidate list
- Descriptor thresholds

## Expected outcomes

- Candidate swap table with SMILES
- Descriptor delta table
- Ranked recommendation

## Measurable evaluation criteria

1. ≥3 candidates parse in RDKit
2. Descriptor deltas computed and tabulated
3. Swap preserves H-bond acceptor count within ±1 (stated)
4. Ranking tied to stated CNS criteria

## Tool mapping

RDKit descriptors (AVAILABLE), retrosynthesis (AVAILABLE, optional feasibility), literature retrieval (AVAILABLE).

Operations that no available tool can enact are explicitly marked UNAVAILABLE in the mapping above and must not be approximated or fabricated by the agent.

## Literature reference data

No experimental results are claimed or fabricated for this specification. Where the benchmark harness designates a reference paper, its quantitative data must be transcribed with source provenance (page/table/scheme) and held evaluator-only before the task is run blind. Until that step is completed, all model outputs are reported as predictions only and no literature-superiority claim is made.

## Known limitations

No permeability assay model; descriptor deltas are proxies, not measurements.

## Scoring

See [scoring.md](scoring.md) — four evaluation dimensions (hypothesis generation, workflow planning, workflow execution, outcome), each 0–10; overall = mean.
