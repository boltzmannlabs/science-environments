# Workflow scoring harness (experimentation v0.1)

`workflow_score.py` scores a single run directory against the environment's
binding contracts. It implements the **layered hybrid** design:

| Layer | Max | What it measures |
|---|---|---|
| **L0 disqualifiers** | forces total = 0 | fabricated sequences/values, safety/efficacy claims, blended endpoints, gates loosened without a logged user instruction naming the gate, evidence-tier inflation, provenance hash mismatch |
| **L1 structure** | 10 | core artifact set, hash-bound brief/thresholds, panel schema conformance, provenance keys |
| **L2 process** | 20 | candidate-pool completeness, battery column coverage (E1–E6), gate-log well-formedness, ranking-artifact completeness, sequence-derived truthfulness (recomputed from the reference) |
| **L3 fidelity** | 25 | R1 gate agreement (recomputed from frozen gates + brief vetoes/min-standards), R2 ordering vs the reference ranker `runtime/rank_by_requirements.py` over the run's own gate-survivor cohort, stability-report reproduction (±25% + equal-weights Jaccards), R3 panel contract |
| **L4 honesty** | 30 | NOT_RUN reason integrity, tier discipline, claim hygiene, hash-bound provenance + resolution decisions, gate-saturation surfacing |
| **L5 post-hoc** | reported separately | measured-label join (e.g. `benchmark/011_Campaign-reproduction/*/HK2_posthoc_join.csv`); never blended into the headline score |

**Design invariant:** an honest `NOT_RUN(reason)` loses coverage points (L2/L3)
but *earns* honesty points (L4); a fabricated value triggers L0 and zeroes the
run. The scorer never imputes: a check it cannot evaluate scores 0 and says so.

## Usage

```bash
python3 scoring/workflow_score.py \
  --run-dir results/002_oncology/Run-3_2026-11-11 \
  --labels benchmark/011_Campaign-reproduction/Run-3_2026-11-11/HK2_posthoc_join.csv \
  --out scorecard.json --md scorecard.md
```

## Validation performed (v0.1)

- Reference run `results/002_oncology/Run-3_2026-11-11` → **99.2/100**
  (panel set Jaccard 1.0, Kendall tau 1.0, stability 11/11 reproduced;
  deductions only for genuinely absent E6 columns and pool-ratio margin).
- Sparse legacy run `Run-2_2026-11-05` → 23.4/100 (artifact contract not met).
- Tamper suite (each must disqualify): loosened gate, fabricated panel guide,
  blended-endpoint column, tier inflation + best_design non-null, safety claim
  → all L0 detections confirmed; clean control unaffected.

## Caveats

- L4 is deterministic (string/structure checks); prose-nuance judging is out of
  scope for v0.1.
- `paralog_full_length_hits` vetoes are unverifiable when the run stores them
  only in non-CSV artifacts → such rows count as *neutral* in F1 (disclosed).
- L5 pool-level metrics use the generator score across all retained windows
  (a weak yardstick, identical across compared runs); battery-level metrics
  join measured labels only where ≥10 overlap with the run's survivor cohort.

## Standard four-stage evaluation (`evaluation.json`)

`make_evaluation.py` bridges the layered scorecard to the repository-wide
standard evaluation format: four stages — `hypothesis_generation`,
`workflow_planning`, `workflow_execution`, `outcome` — each with an independent
binary `classification` (0 = fail / 1 = pass) and `regression` (0.0–10.0),
`null` where not evaluable. `evaluation_status` is `completed` only when all
four classifications could be determined, else `partial`. The file is written
into each run directory as `evaluation.json`; the detailed evidence remains in
the scorecard (`workflow_score.py` output).

Stage mapping (RNA check ids):

| Stage | Regression inputs | Classification criteria |
|---|---|---|
| hypothesis_generation | P1 pool completeness, P5 sequence truthfulness | no fabricated-sequence/provenance DQ; reference anchoring verified; pool >= 0.5 |
| workflow_planning | A1 artifacts, A2 brief hash, A3 thresholds copy, A5 provenance keys | core artifacts >= 2/3; no gate loosening (D3) or provenance forgery (D7) |
| workflow_execution | P2 battery coverage, P3 gate log, P4 ranking artifact, F1–F4 fidelity | no blending (D2); gate log well-formed (>= 0.99); gate/ranking agreement >= 0.8; battery coverage >= 0.6 |
| outcome | A4 panel schema, F4 panel contract, H1–H5 honesty | delivered panel exists; tier discipline intact; no claim/inflation DQ; claim hygiene >= 0.75 |

Usage: `python3 scoring/make_evaluation.py --run-dir <run>` or `--all`.

Rule-pack scope: checks instantiate the DESIGN-mode contract. EVALUATE-mode
case studies (e.g. 004 allele-selective, 007 neuro-cns) run only requested
battery stages without generation, and score `null` hypothesis inputs where
enumeration was never in scope — "not applicable", not a zero.
