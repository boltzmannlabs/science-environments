# Task 66 — Donor-unit design reasoning for a low-bandgap conjugated polymer

Folder identifier: `task-66-conjugated-polymer-donor-design`. Domain: **Materials chemistry**. Authored 2026-12-08 under the synthetic-chemistry-paper-to-task process (diversified batch); numbering continues sequentially from task-15.

## Scientific problem

Low-bandgap polymer design couples donor strength, quinoidal character, and side-chain placement; reasoning is scattered across polymer papers.

## Main hypothesis

A structural-reasoning pass (donor strength, acceptor co-monomer pairing, side-chain position) over a supplied donor set ranks candidates consistent with the literature-reported bandgaps.

## Task objective

1. Profile a supplied donor-unit set (electron richness, planarity, synthetic accessibility)
2. Pair with a designated acceptor comonomer
3. Reason bandgap/HOMO trends per candidate
4. Rank candidates and compare against literature-reported bandgaps (evaluator-only)

## Input specification

- Donor set SMILES (supplied)
- Acceptor comonomer (supplied)
- Trend-reasoning template
- Literature bandgaps (evaluator-only)

## Expected outcomes

- Donor profile table
- Trend reasoning
- Ranking + verdict

## Measurable evaluation criteria

1. All donors profiled + parsed
2. Trend reasoning internally consistent (HOMO/bandgap direction)
3. Ranking total
4. Verdict honest; no measured bandgap fabrication

## Tool mapping

RDKit (AVAILABLE), literature retrieval (AVAILABLE); polymer-simulation UNAVAILABLE.

Operations that no available tool can enact are explicitly marked UNAVAILABLE in the mapping above and must not be approximated or fabricated by the agent.

## Literature reference data

No experimental results are claimed or fabricated for this specification. Where the benchmark harness designates a reference paper, its quantitative data must be transcribed with source provenance (page/table/scheme) and held evaluator-only before the task is run blind. Until that step is completed, all model outputs are reported as predictions only and no literature-superiority claim is made.

## Known limitations

Trends qualitative; no DFT.

## Scoring

See [scoring.md](scoring.md) — four evaluation dimensions (hypothesis generation, workflow planning, workflow execution, outcome), each 0–10; overall = mean.
