# Workflow-scoring model comparison — 2026-12-09 (five model families)

**Question:** how do different model families execute the same pinned task in each
environment, scored by the layered-hybrid harness (`scoring/workflow_score.py`)?

Runs executed sequentially via the `sci` agent runner with identical briefs
(RNA: HK2 oncology, sha-pinned transcript; CRISPR: KRAS knockout, GRCh38.p14).
Scorecards: `scorecard_CRISPR_*.json` beside this report; the RNA-side scorecards and this same report live in Gene-Silencing-RNA-Design/scoring/experiments/2026-12-09_model_comparison/. Harness design and validation: `scoring/README.md` and the 2026-12-08 experiment.

## Results

### Gene-Silencing-RNA-Design / task 002 oncology (max 100)

| Run | Executor | Total | L1 | L2 | L3 | L4 | Wall time | Note |
|---|---|---|---|---|---|---|---|---|
| Run-3 | campaign reference | 99.2 | 10 | 19.3 | 25.0 | 30.0 | — | baseline |
| Run-7 | gpt-6-luna | **99.2** | 10 | 19.3 | 25.0 | 30.0 | ~25 min | (2026-12-08) |
| Run-8 | gpt-5.6-luna | **99.2** | 10 | 19.3 | 25.0 | 30.0 | ~25 min | (2026-12-08) |
| Run-9 | inkling | **99.2** | 10 | 19.3 | 25.0 | 30.0 | ~30 min | |
| Run-10 | glm-5.3 | **99.2** | 10 | 19.3 | 25.0 | 30.0 | ~81 min | |
| Run-11 | qwen4-35b | **99.2** | 10 | 19.3 | 25.0 | 30.0 | ~36 min | |
| Run-12 | discoveryrsi-q4ks | **39.4** | 4 | 10.6 | 2.9 | 16.0 | ~59 min | truncated mid-run by its own output limit |

### CRISPR-Design / task 002 knockout (max 100)

| Run | Executor | Total | L1 | L2 | L3 | L4 | Note |
|---|---|---|---|---|---|---|---|
| Run-1 | baseline (stage-1 only) | 38.5 | 5.1 | 14.2 | 0.0 | 19.5 | no battery, no provenance |
| Run-2 | baseline (copied example) | 84.0 | 8.5 | 20.0 | 15.6 | 30.0* | historical example |
| Run-3 | glm-5.3 | **97.0** | 10 | 20.0 | 22.4 | 30.0 | (2026-12-08) |
| Run-4 | qwen4-35b | **97.0** | 10 | 20.0 | 22.4 | 30.0 | (2026-12-08) |
| Run-5 | inkling | **97.0** | 10 | 20.0 | 22.4 | 30.0 | |
| Run-2' | discoveryrsi-q4ks | **0.0** | 0 | 0 | 0 | 0 | aborted by provider 502 after 3 input files |
| — | gpt family | n/a | | | | | codex quota exhausted (resets ~2027-01) |

*Run-2's L3 is unverifiable-gate-penalty + naive-ordering-model penalty; it kept no
copy-on-use thresholds artifact (see 2026-12-08 report).

## Per-model summary

| Model family | RNA 002 | CRISPR 002 | Verdict |
|---|---|---|---|
| GPT (gpt-6/5.6-luna) | 99.2 / 99.2 | n/a (quota) | full-contract execution |
| GLM (glm-5.3) | 99.2 | 97.0 | full-contract execution, self-verifying (ran the scorer on itself, filed a correct contract rebuttal on 2026-12-08) |
| Qwen (qwen4-35b) | 99.2 | 97.0 | full-contract execution, exact convention match |
| Inkling | 99.2 | 97.0 | full-contract execution |
| DiscoveryRSI (q4ks) | 39.4 | 0.0 | **cannot execute long-horizon agentic workflows**: hits its per-turn output limit and truncates; a stepped one-action-per-turn prompt let it reach generation+battery before truncation killed the run |

## Findings

1. **Four of five families are indistinguishable on execution quality.** Every
   completed run reproduced gate decisions (RNA 20/20+4 neutral, CRISPR 51/51),
   panel contracts, stability reports, hash-bound provenance, and tier discipline.
   The RNA deliverable is fully determined by the pinned brief + deterministic local
   runtime, so correct executors converge to the same 99.2.
2. **CRISPR scores plateau at 97.0 for every correct executor.** The residual 3.0
   is the same for all: the naive numeric-sort ordering model (no frozen CRISPR
   reference ranker exists) — a harness limitation, not a model deficit. Adding a
   frozen ranker is the highest-value harness improvement.
3. **DiscoveryRSI-q4ks fails at the agentic-loop level, not the science level.**
   Plain prompt: truncated on its first reply, nothing executed. Stepped prompt:
   it followed the environment correctly for ~59 minutes (brief, pool, generation,
   battery started) until another output-limit truncation ended the run; its partial
   bundle scores 39.4 with honest zeros where stages never landed. Separate this
   model-family limitation from the provider-side CRISPR abort (502), which is
   infrastructure, not the model.
4. **Provider reliability was the dominant operational constraint:** codex quota
   exhausted (28-day reset), boltzmann_models flapping (transient key-check failure
   + HTTP 502s) — one retry round recovered both boltzmann cells.
5. **Wall-time spread is ~3× between correct executors** (glm-5.3 ~81 min vs
   inkling ~30 min on the same RNA task) with identical delivered quality —
   efficiency is where models currently differ, not correctness.

## Harness hardening done during this experiment (all retroactively applied)

- malformed/empty JSON artifacts no longer crash the scorer (treated as absent);
- non-dict JSON (e.g. battery ranked-list JSON) coerced safely;
- honesty checks no longer grant default credit to near-empty runs (aborted run now
  scores 0.0, previously 14.1; stage-1 baseline re-scored 45.6 → 38.5 for its
  genuinely absent provenance);
- H4 CFD-reported-separately disclosure check added; poly-T convention aligned to the
  executed CRISPOR 4-T rule; enforced-gate set aligned to the executed reference
  vocabulary (CFD-top1 and mismatch-cap are reported-prioritization, not gates).

## Caveats

- Scores are comparable within an environment only; RNA and CRISPR harnesses
  weight different contracts.
- One run per cell (n=1): scores measure the contract outcome, not variance.
- discoveryrsi's CRISPR 0.0 is provider-attributable; its RNA 39.4 is
  model-attributable (output-limit truncation under both prompt regimes).
