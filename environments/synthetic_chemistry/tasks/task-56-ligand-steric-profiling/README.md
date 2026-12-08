# Task 56 — Ligand steric/electronic profiling for catalyst selection

Folder identifier: `task-56-ligand-steric-profiling`. Domain: **Catalysis**. Authored 2026-12-08 under the synthetic-chemistry-paper-to-task process (diversified batch); numbering continues sequentially from task-15.

## Scientific problem

Ligand selection for couplings is dominated by vague 'bulky/electron-rich' language; quantitative-ish profiling improves decisions.

## Main hypothesis

A structured ligand profile (buried-volume class, donor strength class, rigidity) for a candidate set predicts the literature-best ligand for a designated coupling.

## Task objective

1. Profile ≥4 candidate ligands (structure + class descriptors)
2. Match profiles to the coupling's electronic/steric demands
3. Rank ligands for the coupling
4. Compare against the literature-best ligand (evaluator-only)

## Input specification

- Coupling reaction SMILES (supplied)
- Ligand set SMILES (supplied)
- Profiling template
- Literature-best ligand (evaluator-only)

## Expected outcomes

- Ligand profile table
- Match reasoning
- Ranking + verdict

## Measurable evaluation criteria

1. All ligands parsed and profiled
2. Matching cites coupling demands specifically
3. Ranking total
4. Verdict honest

## Tool mapping

RDKit (AVAILABLE), condition_recommendation (AVAILABLE, contrast), literature retrieval (AVAILABLE); steric-map computation UNAVAILABLE (classes cited).

Operations that no available tool can enact are explicitly marked UNAVAILABLE in the mapping above and must not be approximated or fabricated by the agent.

## Literature reference data

No experimental results are claimed or fabricated for this specification. Where the benchmark harness designates a reference paper, its quantitative data must be transcribed with source provenance (page/table/scheme) and held evaluator-only before the task is run blind. Until that step is completed, all model outputs are reported as predictions only and no literature-superiority claim is made.

## Known limitations

Profile classes are literature-based, not computed %Vbur.

## Scoring

See [scoring.md](scoring.md) — four evaluation dimensions (hypothesis generation, workflow planning, workflow execution, outcome), each 0–10; overall = mean.
