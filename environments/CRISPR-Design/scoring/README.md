# Workflow scoring harness (experimentation v0.1)

`workflow_score.py` scores a single run directory against the CRISPR-Design
binding contracts (task 002 knockout layout and derivatives). Same layered
hybrid as the Gene-Silencing harness:

| Layer | Max | What it measures |
|---|---|---|
| **L0 disqualifiers** | forces total = 0 | spacer/PAM not verifiable against the reference genome (fabricated sequence), safety/efficacy claims, blended endpoint columns, draft gates loosened without a logged user instruction naming the gate, evidence-tier inflation, best_design non-null |
| **L1 structure** | 10 | core artifact set, per-endpoint ranked tables, brief shape, versioned thresholds, provenance keys, pinned reference resolution |
| **L2 process** | 20 | pool completeness, battery column coverage (E1–E6), gate-log well-formedness, endpoint independence (≥2 separate columns), sequence truthfulness — genome-anchored recompute (spacer, GC, poly-T) via the run's `.fai`-indexed GRCh38 FASTA |
| **L3 fidelity** | 25 | R1 gate agreement (recomputed from draft gates + brief vetoes/min-standards, off-target stats rebuilt from `off_target_sites.csv` and Lindel joined per candidate), R2 per-endpoint ordering reproduction, R3 panel contract, Lindel min-standard on panel members |
| **L4 honesty** | 30 | NOT_RUN integrity, tier discipline, claim hygiene, contract disclosures (DRAFT provenance, bulge cap, expression system), provenance + limitations |
| **L5 post-hoc** | not available | no measured in-repo labels for CRISPR; reported as `null` rather than imputed |

**Design invariant:** honest `NOT_RUN(reason)` loses coverage points but earns
honesty points; a fabricated spacer triggers L0 and zeroes the run. A stage-1-only
run (pool + validation, no battery) honestly scores mid-range — that is the
intended signal, not a defect.

## Usage

```bash
python3 scoring/workflow_score.py \
  --run-dir results/002_knockout_gene_disruption/Run-2_2026-11-12 \
  --out scorecard.json --md scorecard.md
```

## Validation performed (v0.1)

- `Run-1_2026-11-10` (stage-1 only) → 46.7/100 — honest partial-execution score.
- `Run-2_2026-11-12` (full artifact layout) → 87.7/100.
- Tamper suite (each must disqualify): fabricated spacer (spacer/PAM/coordinates
  fail genome re-derivation), loosened draft gate, blended-endpoint column,
  best_design non-null, safety claim → all L0 detections confirmed; clean
  controls unaffected.
- Genome-anchored recompute verified on sampled pool rows (spacer-in-genome
  100/100, GC 100/100, poly-T flag 94/100 — flag-convention margin on boundary rows).
- If a run omits a pinned genome, the scorer falls back to the environment's
  indexed GRCh38 copy (public constant) and discloses the fallback in `notes`.

## Caveats

- Gate-status semantics: empty/`PASS`/`ELIGIBLE` treated as pass; any named
  status as fail. Runs using different status vocabularies should extend
  `recompute_gates`.
- `seq30` flank conventions differ between runs for minus-strand spacers; the
  fabrication check therefore uses spacer+PAM+coordinates, not the stored 30-mer.
- L3 fidelity here is *rule recompute* (the CRISPR ranking runtime is still
  DRAFT; no frozen reference ranker exists yet), so it cannot catch a
  deterministic-but-wrong preference weighting the way the RNA harness can.

## Standard four-stage evaluation (`evaluation.json`)

`make_evaluation.py` bridges the layered scorecard to the repository-wide
standard evaluation format: four stages — `hypothesis_generation`,
`workflow_planning`, `workflow_execution`, `outcome` — each with an independent
binary `classification` (0 = fail / 1 = pass) and `regression` (0.0–10.0),
`null` where not evaluable; `evaluation_status` `completed`/`partial`.
Written into each run directory as `evaluation.json`.

Stage mapping (CRISPR check ids): hypothesis_generation = P1 + P5 + A6;
workflow_planning = A1 + A2 + A3 + A4 + A5; workflow_execution = P2 + P3 + P4 + F1 + F2;
outcome = F3 + F4 + H1–H5. Classification criteria and disqualifier effects mirror
the RNA twin (`Gene-Silencing-RNA-Design/scoring/make_evaluation.py` docstring),
with the CRISPR gate semantics documented above (CFD and mismatch-cap are
report-not-enforce dimensions).

Usage: `python3 scoring/make_evaluation.py --run-dir <run>` or `--all`.

Rule-pack scope: the checks instantiate the DESIGN-mode (knockout-family)
contract. Runs whose application is review-only (e.g. 010 diagnostics), inactive
(012 plant), or otherwise non-generation score `null` hypothesis/planning inputs
where no enumeration was ever in scope — an honest "not applicable", not a zero.
