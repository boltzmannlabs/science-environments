# Workflow — run_001_rfd2_mpnn_placer_20261203_093411_ddb46a

Task: `TASK-002` ([Cysteine hydrolase design](../../../tasks/TASK-002-rfdiffusion2-cysteine-hydrolase/task.md))  
SCI Session: `20261203_093411_ddb46a` (`Denovo_2`)  
Controller Predecessor Run ID: `de378636bc1b4ecb9c4229e8d67a9ccd`

## Objective and inputs

Design a de novo cysteine hydrolase for 4-methylumbelliferyl butyrate hydrolysis by scaffolding the papain catalytic motif (PDB `1PPN`: Gln19, Ser24–Trp26 local context, Cys25, His159, Asn175) around the first covalent tetrahedral intermediate (`XTI`), designing sequences while fixing catalytic identities, independently predicting sequence-only folds, and sampling 50-model substrate-bound and acyl-enzyme (`XAC`) conformational ensembles.

Raw source coordinates are preserved in [`inputs/raw/`](inputs/raw/1ppn_source.pdb), final prepared stage inputs in [`inputs/processed/`](inputs/processed/), execution scripts in [`code/`](code/), and execution logs and cumulative usage ledgers in [`logs/`](logs/). Input checksums are recorded in [`input_manifest.json`](input_manifest.json).

## Performed steps

| Stage | Purpose | Tools and execution source | Status |
| --- | --- | --- | --- |
| S0_controller_prep | Verify PDB `1PPN` via ToolUniverse, build 30-atom fixed catalytic mask, run frozen controller preparation/review/repair | ToolUniverse MCP (`PDB_inspect_structure`, `RCSBData_get_assembly`, `PDBe_get_structure_ligands`), RDKit, frozen `scripts/run.py` | Blocked pre-generation (reviewer `BLOCKED`); preserved |
| S1_conformer_repair | Converge first tetrahedral-intermediate conformer (`XTI`, R-stereochemistry, −1 charge, Cys25 SG–C4 covalent bond) with 30/30 fixed source atoms unchanged; verify native RFdiffusion2 parsing | `code/prepare_ti.py`, `code/repair_selected_conformer.py`, `code/verify_repaired_parse.py` (RDKit 2024.3.5, SciPy 1.13.1 L-BFGS-B, native RFdiffusion2 parser) | Completed (1,827 iterations; all declared tolerances met) |
| S2_backbone_generation | Generate 103-residue de novo scaffold preserving the catalytic motif and covalent `XTI` ligand (200 denoising timesteps, deterministic seed 42, ORI placed at 30-atom catalytic centroid) | `code/run_backbone_generation.py` with local RFdiffusion2 (`RFD_173.pt`, commit `d365cbf4db3958814a9f8e4f6f94fa309dfebc2b`, RTX 3060 GPU, 1,422.8 s) | Completed (1 backbone) |
| S3_sequence_design | Design 2 sequences with catalytic residues fixed (`A19 S`, `A20 C`, `A21 W`, `A55 H`, `A85 N`, `A92 Q`) and pack side chains | `code/run_ligandmpnn.py` with LigandMPNN (`s25_r010_t300_p.pt`, `s_300756.pt`, T=0.1, seed 4720, CPU, 8.1 s) | Completed (2 sequences) |
| S4_independent_fold | Sequence-only monomer structure prediction for `TASK002_des0` and `TASK002_des1`; global and catalytic Cα RMSD vs generated backbone | Boltzmann `Protein_Structure_Prediction` (hosted job `6b12b1d9c6a4dbe3fbcefec0`) | Completed (2 folds; `des0` carried forward) |
| S5_ensembles | Prepare covalent `XTI` (18 heavy atoms) and post-collapse thioester `XAC` (5 heavy atoms) complexes on `TASK002_des0` backbone; sample 50 models per chemical state on CPU (`OMP_NUM_THREADS=8`) | `code/prepare_placer_input.py`, local PLACER (commit `7dc5563300e7143582d85636bdd413d4c7688e9a`, local fixed-ligand crop patch, `networkx==3.4.2`, `--rerank prmsd`; 6,026 s + 5,738 s) | Completed (50 + 50 models) |
| S6_evaluation | Quantify per-model Kabsch Cα RMSD, `S–C4` distance, `alpha_cat`, oxyanion H-bonds (`Cys20 N–O5`, `Gln92 NE2–O5`) and PLACER self-scores | `code/evaluate_ensembles.py` | Completed (100 models evaluated) |
| S7_refinement_and_review | Multi-cycle alternating redesign + constrained all-atom refinement (task step 3), TM-score novelty search, triad distance filters (`Cys Sγ–His Nδ1`, `His Nε2–Asn Oδ1`), and formal controller reviewer re-acceptance | Not executed in round 1 | Not run |

## Key technical notes

- **Capacity-aware execution:** Initial GPU preflight failed with CUDA out-of-memory while an unrelated quantum calculation used 9,114/12,288 MiB on the RTX 3060. A 5-minute read-only capacity watcher (`11d0e14ceee9`) monitored CPU/GPU availability without interrupting other jobs; GPU denoising ran once the GPU freed, and the two 50-sample PLACER ensembles ran CPU-only when the GPU was occupied again.
- **PLACER covalent-ligand fixes:** Rebuilt the ligand reference SDF (`inputs/processed/xti_placer.sdf`) to the 18-heavy-atom fragment emitted by RFdiffusion2 atomization (matched by element-labeled graph isomorphism to PDB CONECT), passed `--ignore_ligand_hydrogens`, added a fixed-ligand crop-centering fallback in `PLACER/modules/protocol.py` with `--crop_centers L-330-<RES>-C4`, and pinned `networkx==3.4.2`.

## Configuration and results

- [Run configuration](../../../config/tasks/TASK-002/run_001_rfd2_mpnn_placer_20261203_093411_ddb46a.json)
- [Run metadata](run.json)
- [Input manifest](input_manifest.json)
- [Result report](../../../results/TASK-002/run_001_rfd2_mpnn_placer_20261203_093411_ddb46a/REPORT.md)
- [Result provenance](../../../results/TASK-002/run_001_rfd2_mpnn_placer_20261203_093411_ddb46a/provenance.json)
- [Run evaluation](../../../results/TASK-002/run_001_rfd2_mpnn_placer_20261203_093411_ddb46a/evaluation.json)
- [Usage accounting summary](logs/accounting_summary.json)
- [Installed tools inventory](logs/installed_tools_summary.json)
