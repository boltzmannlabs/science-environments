# Workflow — run_001_subagent_20261129T105945Z

Task 022 assesses the released 38-record AB-Bind 1N8Z HER2/trastuzumab panel; no redesign.

1. Research phase: `antibody-specialist-v2` → `monoclonal-research-coordinator` → five approved leaf workers (native IDs sa-0-07d6fa13, sa-0-cff194bb, sa-0-6d78e85c, sa-0-efa8f1e7, sa-0-d1d59327); reviewed portfolio and benchmark protocol frozen before inference.
2. Panel freeze: pinned AB-Bind CSV revision f5af13df; exact `#PDB==1N8Z` records; unlabeled panel and evaluator labels in separate files; mutation insertion-code case normalized per reviewer correction EV2-006; heavy shifted-site count corrected 8/14 per EV2-005.
3. Execution route: Boltzmann stability-binding-ddg wrapper cannot represent the exact substitution identities; GearBind needs license-expired FoldX mutant structures; used the authoritative repository's archived computational scores (FoldX/STATIUM/Rosetta/Discovery Studio) as documented archived predictions. Scores joined by normalized mutation keys to source_row_id, no averaging or transformation.
4. Frozen prediction artifacts hashed before the single evaluator label join; EP01-04 computed with SciPy/sklearn; EP04 emitted undefined for empty improved class; dedup sensitivity secondary.
5. Benchmark comparison scoped separately from paper whole-dataset values.

Constraints: no sequence edits, no sign flip/calibration, no label-driven selection, no relabelling archived predictions as fresh model inference, no unsafe GPU/resource actions.

Written 2026-11-29T11:41:14.759902+00:00.
