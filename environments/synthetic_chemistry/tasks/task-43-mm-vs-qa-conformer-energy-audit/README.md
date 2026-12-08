# Task 43 — MM-vs-quantum conformational energy discrepancy triage

Folder identifier: `task-43-mm-vs-qa-conformer-energy-audit`. Domain: **Computational chemistry**. Authored 2026-12-08 under the synthetic-chemistry-paper-to-task process (diversified batch); numbering continues sequentially from task-15.

## Scientific problem

MM force fields misrank strained or conjugated conformers; teams need cheap triage for which conformers deserve QM re-check.

## Main hypothesis

A triage rule set (strain torsions, conjugation breaks, intramolecular H-bonds, charged-group proximity) flags the conformers that expert review would send to QM.

## Task objective

1. Generate an ensemble for a designated molecule
2. Apply triage rules to each conformer
3. Rank conformers by QM-recheck priority
4. Validate flags against a supplied expert triage list (evaluator-only)

## Input specification

- Molecule SMILES (supplied)
- Triage rule set
- Expert triage list (evaluator-only)

## Expected outcomes

- Per-conformer triage table
- Priority ranking
- Verdict vs expert list

## Measurable evaluation criteria

1. Every conformer scored against every rule
2. Priority ranking deterministic
3. Verdict honest; misses explained
4. No QM energies fabricated

## Tool mapping

RDKit conformers + rule code (AVAILABLE); QM engine UNAVAILABLE.

Operations that no available tool can enact are explicitly marked UNAVAILABLE in the mapping above and must not be approximated or fabricated by the agent.

## Literature reference data

No experimental results are claimed or fabricated for this specification. Where the benchmark harness designates a reference paper, its quantitative data must be transcribed with source provenance (page/table/scheme) and held evaluator-only before the task is run blind. Until that step is completed, all model outputs are reported as predictions only and no literature-superiority claim is made.

## Known limitations

Flags are heuristics, not errors.

## Scoring

See [scoring.md](scoring.md) — four evaluation dimensions (hypothesis generation, workflow planning, workflow execution, outcome), each 0–10; overall = mean.
