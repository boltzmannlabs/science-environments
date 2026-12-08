# Task 20 — Late-stage C–H fluorination site selection

Folder identifier: `task-20-late-stage-fluorination`. Domain: **Synthetic methodology**. Authored 2026-12-08 under the synthetic-chemistry-paper-to-task process (diversified batch); numbering continues sequentially from task-15.

## Scientific problem

Late-stage fluorination site selectivity is driven by electronics/sterics that agents can reason about but no tool currently ranks.

## Main hypothesis

An agent-authored ranking (electronics + sterics + accessibility) correlates with literature-reported major fluorination sites better than random ordering.

## Task objective

1. Enumerate candidate C–H sites on a designated fluoro-target scaffold
2. Rank sites by electronic/steric/accessibility reasoning
3. Compare ranking against literature-reported site (evaluator-only)
4. Run forward prediction as an orthogonal check where applicable

## Input specification

- Fluorination-substrate SMILES (supplied)
- Site-enumeration protocol
- Literature site (evaluator-only)

## Expected outcomes

- Numbered site-ranking table
- Rationale per site
- Top-1 site vs literature-site verdict

## Measurable evaluation criteria

1. All symmetry-unique C–H sites enumerated (RDKit check)
2. Ranking covers ≥70% of sites with rationale
3. Verdict stated (match/partial/miss) without fabrication
4. Forward check recorded or its inapplicability disclosed

## Tool mapping

RDKit site enumeration (AVAILABLE), forward_reaction (AVAILABLE, partial fit), literature retrieval (AVAILABLE); fluorination-selectivity model UNAVAILABLE.

Operations that no available tool can enact are explicitly marked UNAVAILABLE in the mapping above and must not be approximated or fabricated by the agent.

## Literature reference data

No experimental results are claimed or fabricated for this specification. Where the benchmark harness designates a reference paper, its quantitative data must be transcribed with source provenance (page/table/scheme) and held evaluator-only before the task is run blind. Until that step is completed, all model outputs are reported as predictions only and no literature-superiority claim is made.

## Known limitations

No C–H functionalization selectivity model exists; ranking is reasoned, not predicted by tool.

## Scoring

See [scoring.md](scoring.md) — four evaluation dimensions (hypothesis generation, workflow planning, workflow execution, outcome), each 0–10; overall = mean.
