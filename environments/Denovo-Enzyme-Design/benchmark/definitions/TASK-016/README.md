# Benchmark Definition: TASK-016

- **Task:** `TASK-016` (`L`)
- **Verifier Type:** `hybrid_python_plus_judge`
- **Deterministic Check Spec:**
  `hybrid_python_plus_judge` — Python enforces all 3 stage gates (coordinate shell geometry, AF2/Chai-1 scores + metal-competition rejection check, PLACER ensemble attack geometry) + provenance `jobs.json` audit; judge grades hypothesis/planning.

## Reference Data
- Held-out paper baselines and metrics: [references.md](../../reference_data/TASK-016-denovo-zn-metallohydrolase-design/references.md)
