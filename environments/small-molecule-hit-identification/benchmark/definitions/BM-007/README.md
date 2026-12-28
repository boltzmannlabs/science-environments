# BM-007 — De Novo DYRK1A Inhibitor Design Benchmark

**Literature reference:** García et al., *J. Med. Chem.* 2025 ([DOI: 10.1021/acs.jmedchem.5c00512](https://doi.org/10.1021/acs.jmedchem.5c00512)), which combined AI-driven generative design (~10⁴ candidates), structure-based virtual screening on PDB `4YLL`, and experimental validation (compounds 5 and 8: DYRK1A IC₅₀ = 1.0 μM).

## Evaluation protocol and evidence boundary
- **Strictly separate computational predictions from experimental evidence:** Docking scores (`Vina_basic_docking`), sequence-based QSPR `pIC50` surrogates (`global_ic50`), and ADMET classifiers (`Property_Prediction`) are computational estimates only — they do not establish experimental DYRK1A potency, kinome selectivity, or target engagement.
- **Chemical validity & structural audit:** Independently verify every shortlisted SMILES in RDKit for ring integrity, reactive/PAINS/BRENK alerts, tautomer ambiguity, and agreement with the claimed synthetic route.
- **Gate compliance:** Audit shortlist size (10), Harmine calibration, off-target selectivity margins (MAO-A, CLK1, DYRK1B), CNS window, and novelty.

See [REPORT.md](../../../results/TASK-007/RUN-001/REPORT.md) and [evaluation.json](../../../results/TASK-007/RUN-001/evaluation.json).
