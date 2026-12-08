# Task 59 — Photoredox catalyst selection reasoning for a target transformation

Folder identifier: `task-59-photoredox-catalyst-screen-reasoning`. Domain: **Catalysis**. Authored 2026-12-08 under the synthetic-chemistry-paper-to-task process (diversified batch); numbering continues sequentially from task-15.

## Scientific problem

Photoredox selection is redox-matching work (excited-state potentials vs substrate windows) rarely structured for agents.

## Main hypothesis

A redox-window matching analysis (cited excited-state potentials vs substrate oxidation/reduction potentials) identifies viable photocatalyst classes for a designated transformation.

## Task objective

1. Estimate substrate redox windows (cited potentials)
2. Match against photocatalyst classes (cited E*
3. Rank viable classes with margins
4. Flag transformations with no viable class from the cited set

## Input specification

- Transformation SMILES (supplied)
- Potential reference tables (cited)
- Matching template

## Expected outcomes

- Redox-window table
- Class ranking with margins
- Gap flags

## Measurable evaluation criteria

1. All potentials cited with sources
2. Margins computed, not hand-waved
3. Gap flags explicit when margins negative
4. No quantum-yield claims

## Tool mapping

Literature retrieval (AVAILABLE), agent-side calculations (AVAILABLE); photophysics model UNAVAILABLE.

Operations that no available tool can enact are explicitly marked UNAVAILABLE in the mapping above and must not be approximated or fabricated by the agent.

## Literature reference data

No experimental results are claimed or fabricated for this specification. Where the benchmark harness designates a reference paper, its quantitative data must be transcribed with source provenance (page/table/scheme) and held evaluator-only before the task is run blind. Until that step is completed, all model outputs are reported as predictions only and no literature-superiority claim is made.

## Known limitations

Potentials are solvent/condition-dependent; margins approximate.

## Scoring

See [scoring.md](scoring.md) — four evaluation dimensions (hypothesis generation, workflow planning, workflow execution, outcome), each 0–10; overall = mean.
