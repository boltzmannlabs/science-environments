from pathlib import Path
import json, hashlib

ENV = Path("/home/boltzmann10/new_agent_scienece_env/science-environments/environments/antibody_design")
erratum = """
---

## Erratum (post-review, 2026-11-24 — additive; recorded in the task ledger's result_review/RR2_dispositions.md)

1. The Interpretation bullet above overstates the concordant set: **three** candidates — T001-D-001 (+0.161), T001-D-004 (+0.121), T001-D-006 (+0.104) — improve both mean Prodigy dG and mean pair ipTM vs the reference. The frozen rank-1 **T001-D-008** improves mean Prodigy dG only (−9.30 vs −8.55 kcal/mol); its mean pair ipTM 0.4802 is below the reference basis (Δ −0.0606). All published tables carry the correct per-candidate values; rank key (mean dG, frozen) applied correctly.
2. Reference pair-ipTM basis note: deltas use the VH-HER2 record (0.5408) as reference basis while candidate values are two-record means; the true VH/VL reference mean is 0.5424 (uniform +0.0016 effect on published ipTM deltas; changes no ranking or gate outcome).
3. Metric-C denominator: published values are k/40 — the crystal <5 Å analysis contains 40 unique (antibody, HER2) closest pairs (22 VH-side + 18 VL-side); the file's n_pairs counter (47) includes non-unique rows. One denominator is applied identically to reference and candidates.

Independent result review: monoclonal-evidence-reviewer-v2 (native run sa-0-bde83b04, routed antibody-specialist-v2 sa-0-c3347047 -> coordinator sa-0-260fba25); 14 findings, zero blocking, verdict "no scientific correction, rerun or artifact change required". Computational-only completion; no experimental validation performed.
"""
for rel in ("results/task_001_her2_trastuzumab_interaction_optimization/run_002_igdesign_codesign/report.md",
            "results/task_001_her2_trastuzumab_interaction_optimization/run_002_igdesign_codesign/her2_results/report.md"):
    p = ENV/rel
    if "Erratum (post-review" not in p.read_text():
        with open(p, "a") as f:
            f.write(erratum)
        print("appended erratum:", rel)
    print("  sha256:", hashlib.sha256(p.read_bytes()).hexdigest())

# update task-local her2_results copy identically
TR = Path("/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task1_subagent/execution/run_002_igdesign_codesign/her2_results/report.md")
if "Erratum (post-review" not in TR.read_text():
    with open(TR, "a") as f:
        f.write(erratum)
print("task-local report sha256:", hashlib.sha256(TR.read_bytes()).hexdigest())
