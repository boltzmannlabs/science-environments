# Task 28 — Scaffold hopping from a lead series with matched-molecular-pair check

Folder identifier: `task-28-scaffold-hop-audit`. Domain: **Medicinal chemistry**. Authored 2026-12-08 under the synthetic-chemistry-paper-to-task process (diversified batch); numbering continues sequentially from task-15.

## Scientific problem

Scaffold hops preserve potency-relevant topology while changing IP space, but hops are usually validated only by synthesis; computational audits are needed pre-synthesis.

## Main hypothesis

A geometry/topology-aware hop (retained H-bond vectors, retained pharmacophore distances) yields a candidate that passes a matched-pair similarity check against the lead.

## Task objective

1. Extract the pharmacophore (H-bond donors/acceptors, aromatic centroid) of the designated lead
2. Propose ≥2 scaffold replacements preserving the pharmacophore
3. Score hops on 2D similarity and Murcko-frame change
4. Rank hops with rationale; flag synthesis-feasibility concerns

## Input specification

- Lead SMILES (supplied)
- Pharmacophore extraction protocol
- Similarity thresholds
- Reference actives (evaluator-only)

## Expected outcomes

- Pharmacophore map
- ≥2 hop candidates with SMILES
- Ranking + feasibility flags

## Measurable evaluation criteria

1. Pharmacophore features extracted and documented
2. Each hop passes RDKit parse + canonical identity
3. Hop retains ≥2 of the lead's key pharmacophore distances (stated)
4. Feasibility flags include at least synthesis risk per candidate

## Tool mapping

RDKit (AVAILABLE), retrosynthesis (AVAILABLE, for feasibility check), literature retrieval (AVAILABLE).

Operations that no available tool can enact are explicitly marked UNAVAILABLE in the mapping above and must not be approximated or fabricated by the agent.

## Literature reference data

No experimental results are claimed or fabricated for this specification. Where the benchmark harness designates a reference paper, its quantitative data must be transcribed with source provenance (page/table/scheme) and held evaluator-only before the task is run blind. Until that step is completed, all model outputs are reported as predictions only and no literature-superiority claim is made.

## Known limitations

No docking/oracle; potency retention untestable without wet-lab.

## Scoring

See [scoring.md](scoring.md) — four evaluation dimensions (hypothesis generation, workflow planning, workflow execution, outcome), each 0–10; overall = mean.
