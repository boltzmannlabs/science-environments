from pathlib import Path
import json, hashlib

ENV = Path("/home/boltzmann10/new_agent_scienece_env/science-environments/environments/antibody_design")
cmp_path = ENV/"benchmark/monoclonal_antibody_design/task_001_her2_trastuzumab_interaction_optimization/comparison.md"
orig = cmp_path.read_text()

addition = """

## run_002_igdesign_codesign — igdesign co-design on the fixed complex (2026-11-24)

Eight paired candidates (T001-D-001…008, igdesign LM inverse folding, 8–10 CDR mutations each inside mask (a)) were evaluated against the unmodified reference in one matched local-Boltz2 **trimer** lane (seed 20261123; identical YAML/flags; the lane was qualified reference-first with epitope recall 1.000 — replacing run_001's half-chain dimer records). 7/8 candidates pass the frozen retention gate; T001-D-003 is excluded on clashes.

| Candidate | Mut | Mean Prodigy dG ↓ | ΔdG vs ref | Mean pair ipTM ↑ | recall_A | Pairs | Clashes |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| REFERENCE | 0 | −8.55 | — | 0.541 | 1.000 | 0.950 | 1 |
| T001-D-008 | 8 | **−9.30** | **−0.75** | 0.480 | 1.000 | 0.800 | 2 |
| T001-D-001 | 8 | −9.10 | −0.55 | **0.702** | 1.000 | 0.875 | 2 |
| T001-D-004 | 8 | −9.00 | −0.45 | 0.662 | 1.000 | 0.850 | **0** |
| T001-D-006 | 7 | −8.95 | −0.40 | 0.645 | 1.000 | 0.850 | 2 |
| T001-D-007 | 8 | −8.65 | −0.10 | 0.630 | 1.000 | 0.925 | 3 |
| T001-D-005 | 10 | −8.50 | +0.05 | 0.588 | 1.000 | 0.900 | 3 |
| T001-D-002 | 8 | −8.30 | +0.25 | 0.499 | 0.895 | 0.725 | 3 |
| T001-D-003 | 9 | −8.45 | +0.10 | 0.453 | 0.895 | 0.775 | 4 (gate fail) |

Rank key (frozen pre-scoring): mean Prodigy dG of the VH-HER2/VL-HER2 records ascending; tie-break higher mean pair ipTM. Reference VH/VL dG −9.0/−8.1.

Comparability: all values are within-protocol comparisons against the matched predicted reference (R1 rows in this run's `benchmark_comparison.csv`). The published Ab-SELDON REF15 REU endpoints remain **non-comparable** (different score family, reduced 122-aa construct) and appear only as source-reported control rows (R2); run_001 values are retained as historical context (R4) with the half-chain-dimer caveat. Disclosed confound: de novo single-sequence predictions carry pose RMSDs (12–77 Å) and construct-varying HER2 global fold; retention is gated on distance-derived contact sets, not RMSD. Not run this pass: Stability-Binding DDG (sign control unresolved), humanness (unresolved), Mol_Probity/tm_align.

Evidence: [run_002 metrics](../../../results/task_001_her2_trastuzumab_interaction_optimization/run_002_igdesign_codesign/her2_results/metrics.json) · [run_002 shortlist](../../../results/task_001_her2_trastuzumab_interaction_optimization/run_002_igdesign_codesign/her2_results/shortlist.csv) · [run_002 report](../../../results/task_001_her2_trastuzumab_interaction_optimization/run_002_igdesign_codesign/her2_results/report.md).
"""

assert "run_002_igdesign_codesign" not in orig, "comparison already updated"
cmp_path.write_text(orig + addition)
print("comparison.md updated (additive; run_001 content preserved)")
print("new sha256:", hashlib.sha256(cmp_path.read_bytes()).hexdigest())
