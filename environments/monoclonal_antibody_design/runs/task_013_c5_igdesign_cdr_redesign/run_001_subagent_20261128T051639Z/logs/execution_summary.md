# Execution summary — run_001_subagent_20261128T051639Z

Preparation: verified pinned inputs; verified VH 122 / VL 107 variable domains from 5I5K ATOM records with native CDRs at VH 26–33 / 51–58 / 97–111; retained saved 200-residue antigen crop and labile numbering namespaces.

Tools: IgDesign local fp16 memory-safe wrapper (checkpoints igdesign_acvr2b_holdout.ckpt + igmpnn_acvr2b_holdout.ckpt) for masked reconstruction; position-aligned AAR evaluator (stdlib); ESMFold esmfold_v1 (local, esm 2.0.0) for matched structural models; CA Kabsch framework-fit scRMSD evaluator.

Outputs: 202 generated samples (2 scopes × 1-shot + 100-pool) with per-execution receipts; 202 per-sample AAR rows; 4 ranked paired VH/VL candidates plus reference; 5 accepted ESMFold models; c5_results bundle with the five required deliverables plus metrics_samples.csv and structures/.

Counts and decisions: 1 pilot + 4 accepted generation executions; two launch attempts deferred at ≥90% measured GPU utilisation and retried only when clear; no resubmission of accepted work. All 202 designed CDRs held the allowed length; zero framework mutations outside masks; VL byte-identical for every candidate. Native self-check 0.000 Å. Released reference values kept source-reported and separate from executed values. No experimental claims.
