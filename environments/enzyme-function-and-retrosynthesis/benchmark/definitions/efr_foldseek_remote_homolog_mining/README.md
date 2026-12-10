# Benchmark Definition: efr_foldseek_remote_homolog_mining

- **Task:** `efr_foldseek_remote_homolog_mining` (`M`)
- **Verifier Type:** `hybrid_python_plus_judge`
- **Deterministic Check Spec:**
  `hybrid_python_plus_judge` — Python parses Foldseek `.m8` / TM-align outputs, verifies sequence identity `< 25%` against matched template (true twilight-zone gate), recomputes `TM-score` and EC transfer `Hit@1`/`AUROC`; judge evaluates 3D active-site superposition and catalytic-triad conservation in `REPORT.md`.

## Reference Data
- Held-out paper baselines and metrics: [references.md](../../reference_data/efr_foldseek_remote_homolog_mining/references.md)
