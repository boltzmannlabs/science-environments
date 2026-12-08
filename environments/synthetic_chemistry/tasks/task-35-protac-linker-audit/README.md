# Task 35 — PROTAC linker audit: length/composition vs ternary-complex plausibility

Folder identifier: `task-35-protac-linker-audit`. Domain: **Medicinal chemistry**. Authored 2026-12-08 under the synthetic-chemistry-paper-to-task process (diversified batch); numbering continues sequentially from task-15.

## Scientific problem

PROTAC design over-relies on rule-of-thumb linker lengths; composition (PEG/alkyl/piperidine) and terminal functional-group effects are under-audited.

## Main hypothesis

Linker-length and composition choices for a designated warhead–E3-ligand pair can be audited against known ternary-complex geometry heuristics, producing a ranked linker set.

## Task objective

1. Identify warhead and E3-ligand warheads on a designated bifunctional candidate
2. Audit linker length/composition against geometry heuristics (≥6 heuristics documented)
3. Propose ≥2 linker variants with rationale
4. Flag Hook-effect (bimolecular complexation) risks at candidate concentrations

## Input specification

- Bifunctional candidate SMILES (supplied)
- Linker-heuristic table
- Concentration scenario list

## Expected outcomes

- Component audit
- Linker variant table
- Hook-effect risk flags

## Measurable evaluation criteria

1. Both end-groups identified structurally
2. ≥6 heuristics applied with per-variant scores
3. Hook-effect flags tie to stated concentrations
4. No degradation-activity claims

## Tool mapping

RDKit (AVAILABLE), retrosynthesis (AVAILABLE, feasibility), literature retrieval (AVAILABLE); ternary-complex model UNAVAILABLE.

Operations that no available tool can enact are explicitly marked UNAVAILABLE in the mapping above and must not be approximated or fabricated by the agent.

## Literature reference data

No experimental results are claimed or fabricated for this specification. Where the benchmark harness designates a reference paper, its quantitative data must be transcribed with source provenance (page/table/scheme) and held evaluator-only before the task is run blind. Until that step is completed, all model outputs are reported as predictions only and no literature-superiority claim is made.

## Known limitations

No DC50/Dmax prediction; geometry heuristics are literature-derived.

## Scoring

See [scoring.md](scoring.md) — four evaluation dimensions (hypothesis generation, workflow planning, workflow execution, outcome), each 0–10; overall = mean.
