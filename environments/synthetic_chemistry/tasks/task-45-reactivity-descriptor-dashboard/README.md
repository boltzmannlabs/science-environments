# Task 45 — Electrophilicity/nucleophilicity descriptor dashboard for a monomer set

Folder identifier: `task-45-reactivity-descriptor-dashboard`. Domain: **Computational chemistry**. Authored 2026-12-08 under the synthetic-chemistry-paper-to-task process (diversified batch); numbering continues sequentially from task-15.

## Scientific problem

Monomer reactivity matching (for polymerization choice) relies on scattered HOMO/LUMO or q+ descriptors; a consistent dashboard is rare.

## Main hypothesis

A consistent descriptor dashboard (electrophilicity index proxies, frontier-orbital surrogates, steric descriptors) predicts compatible monomer pairs for radical/ionic polymerization better than intuition on a supplied pair set.

## Task objective

1. Compute descriptor proxies for a supplied monomer set
2. Score cross-compatibility pairs (donor–acceptor logic)
3. Rank compatible pairs
4. Compare against supplied experimental compatibility labels (evaluator-only)

## Input specification

- Monomer set SMILES (supplied)
- Descriptor definitions
- Compatibility labels (evaluator-only)

## Expected outcomes

- Descriptor dashboard
- Pair-compatibility ranking
- Verdict vs labels

## Measurable evaluation criteria

1. Dashboard covers 100% of monomers
2. Pair scoring rule documented
3. Ranking total and deterministic
4. Verdict honest with per-pair misses explained

## Tool mapping

RDKit descriptors (AVAILABLE), agent-side scoring (AVAILABLE); DFT descriptors UNAVAILABLE (proxies only).

Operations that no available tool can enact are explicitly marked UNAVAILABLE in the mapping above and must not be approximated or fabricated by the agent.

## Literature reference data

No experimental results are claimed or fabricated for this specification. Where the benchmark harness designates a reference paper, its quantitative data must be transcribed with source provenance (page/table/scheme) and held evaluator-only before the task is run blind. Until that step is completed, all model outputs are reported as predictions only and no literature-superiority claim is made.

## Known limitations

Orbital surrogates, not DFT.

## Scoring

See [scoring.md](scoring.md) — four evaluation dimensions (hypothesis generation, workflow planning, workflow execution, outcome), each 0–10; overall = mean.
