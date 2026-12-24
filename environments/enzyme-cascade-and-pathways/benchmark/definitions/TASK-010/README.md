# Benchmark Definition: ecgem_pputida_co_utilization_pyruvate

- **Task:** `ecgem_pputida_co_utilization_pyruvate` (`M`)
- **Verifier Type:** `hybrid_python_plus_judge`
- **Deterministic Check Spec:**
  `hybrid_python_plus_judge` — (1) `deterministic_python`: solve ecFBA & FVA on the upgraded *P. putida* ecGEM under glucose + cellobiose co-uptake bounds; verify mass/redox balance, proteome pool budget, and pyruvate flux/yield; (2) `llm_judge`: evaluate mechanistic explanation of why proteome saturation triggers aerobic pyruvate overflow and rank proposed metabolic engineering targets.

## Reference Data
- Held-out paper baselines and metrics: [references.md](../../reference_data/ecgem_pputida_co_utilization_pyruvate/references.md)
