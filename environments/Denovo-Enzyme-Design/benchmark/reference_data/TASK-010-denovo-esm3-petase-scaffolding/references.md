# Reference Data (Evaluator-Only): TASK-010

> **Isolation Notice:** Never expose this file to the tested agent during execution.

- **Source:** Hayes et al. (2025), *"Simulating 500 million years of evolution with a language model"* (ESM3), *Science*, DOI: `10.1126/science.ads0018`.
- **Target / Dataset:** PETase (`Ser–His–Asp` catalytic triad) multimodal scaffolding prompts.
- **In Silico Metrics & Acceptance Thresholds:** Triad `cRMSD < 1.5 Å` (permissive `< 2.0 Å`), `scRMSD < 2.0 Å`, `pLDDT > 80`, `pTM > 0.75`, sequence identity `< 60%` vs natural PETase homologs.
