# Task 007 - Comparison report (RUN-001)

## Model vs literature (strict separation - no numerical comparison performed)

- Literature (Collier et al., J. Phys. Chem. B 2026, 130(1), 362-373): 24-solvent computational +
  14-solvent experimental screen; best row 1-butanol 76%.
- Model: forward/retro/impurity jobs only; the condition_recommendation tool (the one that would
  produce a solvent ranking) FAILED in both runs. No solvent ranking was produced, so no comparison
  is possible; the literature row is context only.

## Frozen (2026-12-08) vs re-run (2026-12-21)

| Dimension | Frozen | Re-run | Assessment |
|---|---|---|---|
| forward | 29 predictions, exact top-1 | 28 predictions, exact top-1 | consistent (product identity reproduced) |
| retrosynthesis | 45 routes; top-0 4-bromotoluene + phenylboronic acid (78.01%) | 53 trees; top-0 bromobenzene + p-tolylboronic acid (75.73%) | polarity flip -> model non-determinism; supplied pair outside top-5 in BOTH runs |
| condition | FAILED (Inkling fabrication) | FAILED (Inkling timeout) | reproducible platform limitation |
| impurity | 21 candidates | 21 candidates | consistent counts |

## Verdict

Product identity and impurity profile reproduce across runs; retrosynthesis ranking is unstable
(polarity flip) and the supplied building-block pair is never top-ranked; condition dimension
unavailable. Partial.
