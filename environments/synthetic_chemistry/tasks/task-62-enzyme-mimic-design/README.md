# Task 62 — Bio-inspired catalyst ligand redesign for an oxidation step

Folder identifier: `task-62-enzyme-mimic-design`. Domain: **Catalysis**. Authored 2026-12-08 under the synthetic-chemistry-paper-to-task process (diversified batch); numbering continues sequentially from task-15.

## Scientific problem

Bio-inspired oxidation catalysts fail when the synthetic ligand cannot reproduce the enzyme's second-sphere interactions; systematic redesign reasoning is scarce.

## Main hypothesis

A second-sphere interaction map (H-bond donors, hydrophobic pocket, proton relays) of an enzyme motif guides ligand edits that plausibly improve a designated oxidation.

## Task objective

1. Map the enzyme's second-sphere interactions for the motif
2. Identify the synthetic ligand's missing interactions
3. Propose ≥3 ligand edits adding the missing interactions
4. Rank edits by feasibility + expected gain; label all untested

## Input specification

- Enzyme-motif description (supplied)
- Synthetic ligand SMILES (supplied)
- Edit template
- Literature outcome (evaluator-only)

## Expected outcomes

- Second-sphere map
- Ligand edit table
- Ranked proposals + verdict

## Measurable evaluation criteria

1. Map covers ≥3 interaction types
2. Every edit is a valid SMILES edit of the ligand (RDKit)
3. Ranking cites the map
4. All proposals labeled untested

## Tool mapping

RDKit (AVAILABLE), retrosynthesis (AVAILABLE, feasibility), literature retrieval (AVAILABLE); enzyme-design engine UNAVAILABLE.

Operations that no available tool can enact are explicitly marked UNAVAILABLE in the mapping above and must not be approximated or fabricated by the agent.

## Literature reference data

No experimental results are claimed or fabricated for this specification. Where the benchmark harness designates a reference paper, its quantitative data must be transcribed with source provenance (page/table/scheme) and held evaluator-only before the task is run blind. Until that step is completed, all model outputs are reported as predictions only and no literature-superiority claim is made.

## Known limitations

No activity prediction; edits are hypotheses.

## Scoring

See [scoring.md](scoring.md) — four evaluation dimensions (hypothesis generation, workflow planning, workflow execution, outcome), each 0–10; overall = mean.
