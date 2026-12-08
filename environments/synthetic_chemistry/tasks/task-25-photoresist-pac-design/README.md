# Task 25 — Photoresist component design: PAC/acidity-reasoning task

Folder identifier: `task-25-photoresist-pac-design`. Domain: **Synthetic methodology**. Authored 2026-12-08 under the synthetic-chemistry-paper-to-task process (diversified batch); numbering continues sequentially from task-15.

## Scientific problem

Chemically amplified resists couple polymer backbone, photoacid generator (PAG), and base into a narrow processing window; design reasoning is literature-spread.

## Main hypothesis

A component-set design (backbone class + PAG + quencher) for a designated node can be justified by acidity, dissolution-contrast, and transparency reasoning without wet-lab data.

## Task objective

1. Specify a backbone class with rationale (etch resistance, adhesion)
2. Select a PAG class and justify (acid strength, absorption match)
3. Add base/quencher reasoning for blur control
4. Produce a component-set table with trade-off analysis

## Input specification

- Target lithography node (supplied)
- Component-class reference table
- Trade-off matrix template

## Expected outcomes

- Component-set table
- Trade-off analysis memo

## Measurable evaluation criteria

1. Backbone/PAG/quencher classes all specified with rationale
2. Trade-off matrix covers ≥3 axes (sensitivity, resolution, LER)
3. No measured resist-performance numbers fabricated
4. Absorption/acid-strength reasoning internally consistent

## Tool mapping

Literature retrieval (AVAILABLE), RDKit for PAG structures (AVAILABLE); lithography simulation UNAVAILABLE.

Operations that no available tool can enact are explicitly marked UNAVAILABLE in the mapping above and must not be approximated or fabricated by the agent.

## Literature reference data

No experimental results are claimed or fabricated for this specification. Where the benchmark harness designates a reference paper, its quantitative data must be transcribed with source provenance (page/table/scheme) and held evaluator-only before the task is run blind. Until that step is completed, all model outputs are reported as predictions only and no literature-superiority claim is made.

## Known limitations

No exposure/develop simulation; performance claims limited to literature-cited ranges.

## Scoring

See [scoring.md](scoring.md) — four evaluation dimensions (hypothesis generation, workflow planning, workflow execution, outcome), each 0–10; overall = mean.
