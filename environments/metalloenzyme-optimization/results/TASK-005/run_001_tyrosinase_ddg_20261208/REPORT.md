# Results — TASK-005 / run_001_tyrosinase_ddg_20261208

## Execution summary
- Task ID: TASK-005
- Run ID: run_001_tyrosinase_ddg_20261208
- Execution status: completed
- Objective: MelC2 (ATX68182.1, 276 aa) folding-stability (ddG) improvement with preserved binuclear Cu A/B site, MelC1-mediated maturation and substrate-pocket accessibility.
- Configuration version: 1
- Result path: results/TASK-005/run_001_tyrosinase_ddg_20261208

## Inputs
Parent: MelC2 (ATX68182.1) with MelC1 maturation channel; template: 2ZWD (chain B annotated mainly by MelC1-Cu loading; interface region identified).
Pre-declared mutation policy: editable positions 48 (not protected); protected Cu-coordinating His (H38/H54/H63/H181/H191/H195/H217/H231/H266), pocket and second-shell residues, MelC1 maturation interface (template residues within 8 Å of Caddie chain B or Cu501 loading site).

## Method
Single-substitution screen via ThermoMPNN (job doc_id 6b180767bb060b9fb9af5e8f, 3 replicates, 5,460 rows per replicate). Replicates: 20261208, 20261209. No multi-mutant combinations constructed.

## Results
- 20 eligible single-mutant candidates (positive = destabilizing).
- Best: N244G (mean ddG −0.9189 kcal/mol, sd 0.0038).
- 10 template-context no-op entries excluded (ddG ≈ 0).
- No multi-mutant combinations; no variant clears replicate-noise threshold decisively.

## Validation
- Single-mutant screen done; multi-mutant scan not performed.
- No ΔG/Kd/kcat/experimental claims; structural ranking only.

## Scientific interpretation
Design direction preserved (binuclear Cu site + MelC1 maturation + substrate pocket). Candidates are structural rankings, not experimental evidence.

## Limitations
- No multi-mutant epistasis tested.
- No experimental validation.
- 10 no-op entries excluded; replicate noise (sd ~0.004) exceeds signal for several marginal candidates.

## Reproducibility
- run record: runs/TASK-005/run_001_tyrosinase_ddg_20261208/run.json
- input manifest: runs/TASK-005/run_001_tyrosinase_ddg_20261208/inputs/input_manifest.json
- provenance: results/TASK-005/run_001_tyrosinase_ddg_20261208/provenance.json
- evaluation: results/TASK-005/run_001_tyrosinase_ddg_20261208/evaluation.json
