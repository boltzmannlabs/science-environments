# Workflow — run_001_rfd3_mpnn_enzymes_20261203_105002_087ce0

Task: `TASK-003` ([Serine hydrolase motif scaffolding and multistate assessment](../../../tasks/TASK-003-serine-hydrolases/task.md))  
SCI Session: `20261203_105002_087ce0` (`denovo_3`)  
Latest Controller Run ID: `6a10cc3d6bc042c3a6612dd38b33ac60` (`owner_continuation_v6`)

## Objective and inputs

Scaffold the Ser–His–Asp catalytic motif (`A56–60`, `A83–85`, `A113–115`, `B145–147`; catalytic `Ser A58`, `His A84`, `Asp A114`) around the 4-methylumbelliferyl phenylacetate near-tetrahedral state (`TI1`), perform three alternating sequence/refinement cycles, assess independent fold recovery, and evaluate `Ser(Oγ)–His(Nε)–His(Cε)` across 50-sample ensembles in five chemical states (apo, substrate, TI1, acyl-enzyme, TI2).

Raw inputs are preserved in [`inputs/raw/`](inputs/raw/), prepared inputs in [`inputs/processed/`](inputs/processed/), supporting scripts in [`code/`](code/), and execution logs in [`logs/`](logs/).

## Performed steps

| Stage | Purpose | Tools / Source | Status |
| --- | --- | --- | --- |
| S0_prepare | Audit source motif and ligand topology, construct explicit covalent `TI1` mmCIF and 14-residue / 78-atom protected map | `code/prepare_covalent_input.py`, `code/audit_covalent_geometry.py`, ToolUniverse, frozen controller | Accepted (independent review) |
| S1_generate | Generate 187-residue scaffold (`seed=42`) and cycle-1 LigandMPNN sequence `task003_seed42_mpn1`; verify all 14 protected residues (`Ser A58→A48`, `His A84→A82`, `Asp A114→A114`, `B145–147→A141–143`) | Local RFdiffusion3 (`foundry`) + LigandMPNN | Accepted as sequence-only (cycles 2–3 not run) |
| S2_sequence_screen | Predict sequence properties for `task003_seed42_mpn1` (`enzyme_solubility`, `tmPred_enzymes`, `pHPred`) and bind evidence in controller | Boltzmann `Enzymes` (job `6b126896f7964700733123f9`) | Executor completed; independent reviewer stopped by HTTP 429 rate-limit |
| S3_fold | Independent fold recovery and catalytic-site agreement | Queued | Not run |
| S4_refinement_cycles | Cycles 2–3 alternating sequence redesign + constrained all-atom refinement | Queued | Not run |
| S5_multistate_ensembles | Five-state PLACER ensembles (50 samples each: apo, substrate, TI1, acyl, TI2) and independent `Ser(Oγ)–His(Nε)–His(Cε)` distributions | Queued | Not run |

## Configuration and results

- [Run configuration](../../../config/tasks/TASK-003/run_001_rfd3_mpnn_enzymes_20261203_105002_087ce0.json)
- [Run metadata](run.json)
- [Input manifest](input_manifest.json)
- [Result report](../../../results/TASK-003/run_001_rfd3_mpnn_enzymes_20261203_105002_087ce0/REPORT.md)
- [Result provenance](../../../results/TASK-003/run_001_rfd3_mpnn_enzymes_20261203_105002_087ce0/provenance.json)
- [Run evaluation](../../../results/TASK-003/run_001_rfd3_mpnn_enzymes_20261203_105002_087ce0/evaluation.json)
