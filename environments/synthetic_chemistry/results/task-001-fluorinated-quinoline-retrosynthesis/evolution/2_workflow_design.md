# Task 01 — Workflow design

**Phase status:** **Completed (designed and executed)**

## Planned workflow

| Phase | Planned work | Expected deliverable |
|---|---|---|
| Phase 1 | Generate and reconstruct routes | Starting materials, intermediates, products, explicit step counts, model rankings per route |
| Phase 2 | Review top0 step-by-step | Supported steps or explicit contradictions; scores retained as model outputs |
| Phase 3 | Compare with public literature | Paper/source catalog, comparison tables, measured-vs-predicted status, limitations |

## Tools and methods planned

| Stage | Tool/method | Inputs | Origin |
|---|---|---|---|
| Route generation | Boltzmann `retrosynthesis` | target SMILES, experiment label `test_agent` | internal platform (historical) |
| Selected-route review | `forward_reaction`, `atom_mapping`, `impurity_prediction`, `condition_recommendation` | top0 steps | internal platform (historical) |
| Evidence assembly | RDKit, python-docx, Python stdlib | all route/validation artifacts | local |
| Literature comparison | documentary review of public papers/patents | target family | external documentary |

## Parameters / configuration

- 16 routes preserved (top0–top15).
- 56 reaction-node occurrences across routes (not deduplicated).
- top0 reviewed separately (3 steps).
- Report builder and DOCX regeneration optional (local, no live calls).

## Explicit acceptance criteria (from tasks/README.md)

1. Preserve all 16 route proposals, source target SMILES, explicit transformation counts.
2. Record the three selected-route steps and failures without asserting chemistry
   succeeds merely because it maps.
3. List compared references and disclose substrate/access limitations.
4. Show numerical model fields and illustrative products; leave unmeasured target
   yield/selectivity and literature yield error unavailable.
5. Maintain linked, task-scoped outputs that regenerate and pass data consistency tests.

## Design decisions and deviations

- Reported `num_steps` values (e.g. top0 = 20) were separated from explicit tree
  steps (3) and never treated as the authoritative count.
- Model yield fields are shown as illustrative products only (not observed yield).
- No exact-pair literature search was structure-indexed; the search was text-based
  and incomplete.
