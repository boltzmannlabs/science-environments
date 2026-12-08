# Task 41 — Mechanism-to-network mapping for a competing-pathway reaction

Folder identifier: `task-41-reaction-network-mechanism-map`. Domain: **Computational chemistry**. Authored 2026-12-08 under the synthetic-chemistry-paper-to-task process (diversified batch); numbering continues sequentially from task-15.

## Scientific problem

Mechanistic papers describe competing pathways in prose; converting them to a testable network is a distinct skill.

## Main hypothesis

A structured network (nodes = species, edges = elementary steps with barriers class) for a designated competing-pathway reaction exposes which step is rate/ selectivity determining.

## Task objective

1. Parse the mechanism narrative for a designated reaction
2. Build the elementary-step network (nodes/edges, catalyst cycles)
3. Identify the rate- and selectivity-determining steps with reasoning
4. List the experiments that would discriminate the pathways

## Input specification

- Mechanism narrative (supplied, from a designated paper)
- Network schema
- Discriminating-experiment template

## Expected outcomes

- Reaction network (structured)
- RDS analysis
- Discriminating-experiment list

## Measurable evaluation criteria

1. Every intermediate in the narrative appears as a node
2. Catalyst cycle closes (verified by graph check)
3. RDS claim supported by stated energetics reasoning
4. ≥2 discriminating experiments proposed

## Tool mapping

Literature parsing (AVAILABLE), graph checks (agent code, AVAILABLE); kinetic simulation UNAVAILABLE.

Operations that no available tool can enact are explicitly marked UNAVAILABLE in the mapping above and must not be approximated or fabricated by the agent.

## Literature reference data

No experimental results are claimed or fabricated for this specification. Where the benchmark harness designates a reference paper, its quantitative data must be transcribed with source provenance (page/table/scheme) and held evaluator-only before the task is run blind. Until that step is completed, all model outputs are reported as predictions only and no literature-superiority claim is made.

## Known limitations

No barrier computation; classes are qualitative.

## Scoring

See [scoring.md](scoring.md) — four evaluation dimensions (hypothesis generation, workflow planning, workflow execution, outcome), each 0–10; overall = mean.
