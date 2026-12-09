# Evaluation — task_002_tnf_il6r_tandem_scfv_optimization / RUN-20261203-001

Generated: 2026-12-07T00:00:00Z

## Summary

**NOT_COMPARABLE.** The run produced no trajectory and no MM/GBSA calculations
(NVT equilibration failed at steps 0-2 — see results/.../REPORT.md), so there are
no computed values to compare against the published model-1 results. Published
values below are source observations from Heravi et al. 2025 (PMC12511189, Fig. 4/5),
not acceptance thresholds. The source atom selection and partner partition for the
published RMSD/MM-GBSA definitions remain unresolved, so any future rerun comparison
must be qualified accordingly.

## Published observations (source data — no comparison performed)

| metric | published value | source | this run | status |
|---|---|---|---|---|
| model_1 mean RMSD (nm) | 0.73 | Fig. 4 / Table S7 | none | NOT_COMPARABLE (no trajectory) |
| model_1 MM/GBSA (kcal/mol) | -60.0 | Fig. 5 | none | NOT_COMPARABLE (no calculation) |

## Candidate panel eligibility note

Model #1 was built under a declared assumption (exact ESM definition bot-walled);
all 8 panel axes are retained and flagged UNVERIFIED in results/.../candidates.csv.
No candidate was discarded on a predicted-metric basis.

## Verdict per requested check

- Architecture compatibility (both heads contact targets): SUPPORTED at static
  structure level only (interface_analysis.json: Ada-VH/VL vs TNF-alpha;
  Toci-VL/VH vs IL-6R; contacts < 4.5 A). Not MD-supported.
- Published-metric comparison: NOT_COMPARABLE, reason recorded above.