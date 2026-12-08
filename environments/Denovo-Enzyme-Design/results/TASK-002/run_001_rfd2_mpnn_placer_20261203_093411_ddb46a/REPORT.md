# Result report — TASK-002 / run_001_rfd2_mpnn_placer_20261203_093411_ddb46a

## Execution identity

- **Environment:** `Denovo-Enzyme-Design`
- **Task ID:** `TASK-002` ([Cysteine hydrolase design](../../../tasks/TASK-002-rfdiffusion2-cysteine-hydrolase/task.md))
- **Run ID:** `run_001_rfd2_mpnn_placer_20261203_093411_ddb46a`
- **SCI session:** `20261203_093411_ddb46a` (`Denovo_2`)
- **Controller predecessor run ID:** `de378636bc1b4ecb9c4229e8d67a9ccd`
- **Execution status:** `partial` (round-1 end-to-end pipeline executed through 50 + 50 PLACER ensembles and evaluation; multi-cycle refinement beyond round 1, TM-score search, triad distance extraction and formal controller reviewer re-acceptance not run)
- **Scientific outcome:** `Rejected` (0 qualified candidates against `TASK-002` acceptance boundaries; see [`evaluation.json`](evaluation.json))
- **Start / end time (UTC):** `2026-12-03T10:52:03Z` — `2026-12-04T17:40:15Z`
- **Tools / checkpoints:**
  - RFdiffusion2 (`commit d365cbf4db3958814a9f8e4f6f94fa309dfebc2b`, checkpoint `RFD_173.pt`, SHA-256 `590e126057f780afc1249d29545f0f90635562b1a3df5aff013afcfc39c3d3c3`)
  - LigandMPNN (`s25_r010_t300_p.pt`, SHA-256 `f07140513f4d3797ebb3747e9afe869c676e15a37aae576dd1321ce65c0b8a11`; sidechain packing `s_300756.pt`)
  - Boltzmann `Protein_Structure_Prediction` (hosted job `6b12b1d9c6a4dbe3fbcefec0`)
  - PLACER (`commit 7dc5563300e7143582d85636bdd413d4c7688e9a`, local fixed-ligand crop patch, `networkx==3.4.2`)
  - RDKit `2024.3.5`, SciPy `1.13.1`, ToolUniverse MCP

## Configuration

- **Config ID:** `CFG-TASK-002-run_001_rfd2_mpnn_placer_20261203_093411_ddb46a` (version `1`)
- **Configuration file:** [`config/tasks/TASK-002/run_001_rfd2_mpnn_placer_20261203_093411_ddb46a.json`](../../../config/tasks/TASK-002/run_001_rfd2_mpnn_placer_20261203_093411_ddb46a.json)
- **Key parameters:** backbone length `103` aa (drawn from declared `95–185`), `num_designs=1`, `timesteps=200`, `seed=42`; LigandMPNN `T=0.1`, `seed=4720`, `batch_size=2`, `use_ligand_context=True`, 6 fixed catalytic positions; PLACER `n=50` per chemical state (`XTI`, `XAC`), `--fixed_ligand`, `--ignore_ligand_hydrogens`, `--rerank prmsd`, covalent `--bonds A-20-CYS-SG:L-330-<RES>-C4:1.82`, CPU `OMP_NUM_THREADS=8`.

## Inputs

All input files and SHA-256 checksums are recorded in [`input_manifest.json`](../../../runs/TASK-002/run_001_rfd2_mpnn_placer_20261203_093411_ddb46a/input_manifest.json).

- **Raw starting structure:** PDB `1PPN` ([`1ppn_source.pdb`](../../../runs/TASK-002/run_001_rfd2_mpnn_placer_20261203_093411_ddb46a/inputs/raw/1ppn_source.pdb), SHA-256 `85c790c5498b51b6eceda2700e678cda928638e166caac6b25415d73e97b45c2`).
- **Prepared catalytic motif and tetrahedral intermediate (`XTI`):** [`motif_tetrahedral1_repaired.pdb`](../../../runs/TASK-002/run_001_rfd2_mpnn_placer_20261203_093411_ddb46a/inputs/processed/motif_tetrahedral1_repaired.pdb) (SHA-256 `97776557841e3a5a3b4e340eb7e742a1bc4fc3d49c09729edba9d57b0e4c0497`), [`tetrahedral1_capped_repaired.sdf`](../../../runs/TASK-002/run_001_rfd2_mpnn_placer_20261203_093411_ddb46a/inputs/processed/tetrahedral1_capped_repaired.sdf), and ORI-centered [`motif_with_ori.pdb`](../../../runs/TASK-002/run_001_rfd2_mpnn_placer_20261203_093411_ddb46a/inputs/processed/motif_with_ori.pdb). All 30 fixed source atoms from Gln19, Ser24–Trp26, Cys25, His159 and Asn175 were preserved with `0.0 Å` maximum displacement.
- **PLACER covalent complex inputs:** [`des0_xti_complex.pdb`](../../../runs/TASK-002/run_001_rfd2_mpnn_placer_20261203_093411_ddb46a/inputs/processed/des0_xti_complex.pdb) + [`xti_placer.sdf`](../../../runs/TASK-002/run_001_rfd2_mpnn_placer_20261203_093411_ddb46a/inputs/processed/xti_placer.sdf) (18-heavy-atom acylated fragment matching RFdiffusion2 PDB CONECT graph) and [`des0_acyl_complex.pdb`](../../../runs/TASK-002/run_001_rfd2_mpnn_placer_20261203_093411_ddb46a/inputs/processed/des0_acyl_complex.pdb) + [`xac_acyl.sdf`](../../../runs/TASK-002/run_001_rfd2_mpnn_placer_20261203_093411_ddb46a/inputs/processed/xac_acyl.sdf) (5-heavy-atom post-collapse thioester `C1-C2-C3-C4=O5`).

## Method

1. **Preparation and conformer repair:** Verified `1PPN` via ToolUniverse, froze the 30-atom catalytic mask, and converged the capped `R`-stereochemistry tetrahedral intermediate (`XTI`, −1 formal charge on oxyanion `O5`, covalent `Cys25 SG–C4` bond) via L-BFGS-B (`1,827` iterations, objective `41.96 → 38.82`). Verified native RFdiffusion2 parsing (1 covalent `SG` bond, 24 tokens, −1 ligand charge).
2. **Backbone generation:** Placed the `ORI` HETATM token at the centroid of the 30 fixed catalytic atoms and executed 200-step deterministic RFdiffusion2 denoising (`RFD_173.pt`, seed `42`, RTX 3060 GPU, `1,422.8 s`) to produce a 103-residue chain A scaffold with chain B `XTI` (residue 330, 18 heavy atoms). Mapped `1PPN` residues to design numbering: `A19→A92 (GLN)`, `A24→A19 (SER)`, `A25→A20 (CYS)`, `A26→A21 (TRP)`, `A159→A55 (HIS)`, `A175→A85 (ASN)`.
3. **Sequence design:** Executed LigandMPNN (`s25_r010_t300_p.pt`, `T=0.1`, seed `4720`, CPU, `8.1 s`) fixing all 6 catalytic positions, yielding `TASK002_des0` and `TASK002_des1` (103 aa each) with packed side chains.
4. **Independent fold prediction:** Submitted both sequences to Boltzmann `Protein_Structure_Prediction` (job `6b12b1d9c6a4dbe3fbcefec0`) and measured global and catalytic Cα RMSD after Kabsch alignment against the generated backbone.
5. **Multistate conformational ensembles:** Executed 50-sample PLACER predictions on CPU (`OMP_NUM_THREADS=8`) for `TASK002_des0` in both the covalent substrate-bound (`XTI`, `6,026.2 s`) and covalent acyl-enzyme (`XAC`, `5,738.5 s`) states using `--fixed_ligand`, `--ignore_ligand_hydrogens`, `--crop_centers`, `--bonds`, and `--rerank prmsd`.
6. **Evaluation:** Computed per-model backbone Cα RMSD, `S–C4` distance, `alpha_cat`, oxyanion H-bond distances (`Cys20 N–O5`, `Gln92 NE2–O5`), and PLACER self-scores across all 100 models.

Stages planned in `task.md` but **not executed** in this run: multi-backbone initial designability screening, alternating sequence redesign and constrained all-atom refinement beyond cycle 1 (task step 3), PDB TM-score novelty search, triad distance extraction (`Cys Sγ–His Nδ1`, `His Nε2–Asn Oδ1`), and formal controller reviewer re-acceptance.

## Generated artifacts

All 13 generated scientific artifacts are stored under `artifacts/` using the mandatory repository component order (`<artifact_id>_<tool_name>_<timestamp_utc>_<run_reference>_<model_identifier>_<parameters>.<extension>`) with original tool filenames and verified SHA-256 checksums recorded in [`provenance.json`](provenance.json):

| Artifact | Stage / Role | Original tool filename |
| --- | --- | --- |
| [`art001_rfdiffusion2_20261204T113252Z_ddb46a_rfd173_len103_t200_seed42.pdb`](artifacts/art001_rfdiffusion2_20261204T113252Z_ddb46a_rfd173_len103_t200_seed42.pdb) | Generated 103-aa backbone + `XTI` | `backbone_0-atomized-bb-True.pdb` |
| [`art002_rfdiffusion2_20261204T113253Z_ddb46a_rfd173_len103_t200_seed42.trb`](artifacts/art002_rfdiffusion2_20261204T113253Z_ddb46a_rfd173_len103_t200_seed42.trb) | RFdiffusion2 residue/contig mapping | `backbone_0-atomized-bb-True.trb` |
| [`art003_rfdiffusion2_20261204T113253Z_ddb46a_rfd173_len103_t200_seed42_unidealized.pdb`](artifacts/art003_rfdiffusion2_20261204T113253Z_ddb46a_rfd173_len103_t200_seed42_unidealized.pdb) | Unidealized generated backbone | `unidealized/backbone_0-atomized-bb-True.pdb` |
| [`art004_ligandmpnn_20261204T122231Z_ddb46a_s25r010t300p_t0.1_seed4720_b2.fa`](artifacts/art004_ligandmpnn_20261204T122231Z_ddb46a_s25r010t300p_t0.1_seed4720_b2.fa) | Raw LigandMPNN FASTA (mask + 2 designs) | `backbone_0-atomized-bb-True.fa` |
| [`art005_ligandmpnn_20261204T122231Z_ddb46a_s25r010t300p_t0.1_seed4720_id0_packed.pdb`](artifacts/art005_ligandmpnn_20261204T122231Z_ddb46a_s25r010t300p_t0.1_seed4720_id0_packed.pdb) | Packed structure (`TASK002_des0`) | `backbone_0-atomized-bb-True_0_1.pdb` |
| [`art006_ligandmpnn_20261204T122231Z_ddb46a_s25r010t300p_t0.1_seed4720_id1_packed.pdb`](artifacts/art006_ligandmpnn_20261204T122231Z_ddb46a_s25r010t300p_t0.1_seed4720_id1_packed.pdb) | Packed structure (`TASK002_des1`) | `backbone_0-atomized-bb-True_1_1.pdb` |
| [`6b12b1d9c6a4dbe3fbcefec0-des0_boltzmann-psp_20261204T123753Z_ddb46a_monomer-psp_des0.pdb`](artifacts/6b12b1d9c6a4dbe3fbcefec0-des0_boltzmann-psp_20261204T123753Z_ddb46a_monomer-psp_des0.pdb) | Independent fold (`TASK002_des0`) | `TASK002_des0.pdb` |
| [`6b12b1d9c6a4dbe3fbcefec0-des1_boltzmann-psp_20261204T123753Z_ddb46a_monomer-psp_des1.pdb`](artifacts/6b12b1d9c6a4dbe3fbcefec0-des1_boltzmann-psp_20261204T123753Z_ddb46a_monomer-psp_des1.pdb) | Independent fold (`TASK002_des1`) | `TASK002_des1.pdb` |
| [`6b12b1d9c6a4dbe3fbcefec0-summary_boltzmann-psp_20261204T123744Z_ddb46a_monomer-psp_des0-des1.csv`](artifacts/6b12b1d9c6a4dbe3fbcefec0-summary_boltzmann-psp_20261204T123744Z_ddb46a_monomer-psp_des0-des1.csv) | Boltzmann confidence summary | `result_summary-1.csv` |
| [`art010_placer_20261204T172953Z_ddb46a_placer-7dc5563_state-xti_n50_rerank-prmsd.pdb`](artifacts/art010_placer_20261204T172953Z_ddb46a_placer-7dc5563_state-xti_n50_rerank-prmsd.pdb) | Substrate-bound 50-model ensemble (`XTI`) | `des0_xti_complex_model.pdb` |
| [`art011_placer_20261204T172953Z_ddb46a_placer-7dc5563_state-xti_n50_rerank-prmsd.csv`](artifacts/art011_placer_20261204T172953Z_ddb46a_placer-7dc5563_state-xti_n50_rerank-prmsd.csv) | Substrate-bound PLACER scores (50 rows) | `des0_xti_complex.csv` |
| [`art012_placer_20261204T173741Z_ddb46a_placer-7dc5563_state-xac_n50_rerank-prmsd.pdb`](artifacts/art012_placer_20261204T173741Z_ddb46a_placer-7dc5563_state-xac_n50_rerank-prmsd.pdb) | Acyl-enzyme 50-model ensemble (`XAC`) | `des0_acyl_complex_model.pdb` |
| [`art013_placer_20261204T173741Z_ddb46a_placer-7dc5563_state-xac_n50_rerank-prmsd.csv`](artifacts/art013_placer_20261204T173741Z_ddb46a_placer-7dc5563_state-xac_n50_rerank-prmsd.csv) | Acyl-enzyme PLACER scores (50 rows) | `des0_acyl_complex.csv` |

## Results

### 1. Preparation and generated backbone

- **Repaired motif:** `covalent S–C = 1.812 Å`, `alpha_cat = 76.38°` (target `76 ± 5°`), `chi_oxy = 30.25°` (target `30 ± 5°`), `Cys25 N–O5 = 2.938 Å`, `Gln19 NE2–O5 = 2.854 Å`, `His159 ND1–O6 = 2.902 Å` (targets `2.9 ± 0.1 Å`). All 30 fixed atoms unchanged (`0.0 Å`).
- **RFdiffusion2 backbone (`art001`):** 103 residues + 18-heavy-atom `XTI`. Internal covalent and oxyanion distances preserved (`S–C4 1.812 Å`, `alpha_cat 76.39°`, `chi_oxy 30.21°`, `Cys20 N–O5 2.915 Å`, `Gln92 NE2–O5 2.853 Å`). Kabsch-aligned 53-atom motif heavy-atom RMSD = **`2.826 Å`** (exceeds published `< 1.0 Å` filter).

### 2. Sequence design and independent fold recovery

| Candidate | Length | Catalytic identities | MPNN conf / lig conf | Boltzmann pLDDT | Boltzmann pTM | Global Cα RMSD (Å) | Catalytic Cα RMSD (Å) | Selection |
| --- | ---: | --- | --- | ---: | ---: | ---: | ---: | --- |
| `TASK002_des0` | 103 | 6/6 (`S19,C20,W21,H55,N85,Q92`) | `0.3638` / `0.4277` | `66.7` | `0.477` | `12.03` | `4.31` | Carried to round-1 ensembles; **not qualified** |
| `TASK002_des1` | 103 | 6/6 (`S19,C20,W21,H55,N85,Q92`) | `0.3961` / `0.4537` | `68.1` | `0.453` | `21.05` | `12.62` | Excluded after fold disagreement; **not qualified** |

### 3. PLACER multistate ensembles (`TASK002_des0`, 50 models per state)

| State | Models | Backbone Cα RMSD (Å) | PLACER pRMSD mean (best) | PLACER pLDDT mean | PLACER FAPE mean | S–C4 median / mean (range, Å) | `alpha_cat` median / mean (°) | `Cys20 N–O5` median / mean (range, Å) | `Gln92 NE2–O5` median / mean (range, Å) |
| --- | ---: | ---: | --- | ---: | ---: | --- | --- | --- | --- |
| Substrate-bound (`XTI`) | 50 | `0.091 ± 0.005` | `3.077` (`2.624`) | `0.704` | `1.545` | `1.557` / `1.507` (`1.099–1.828`) | `105.9` / `106.7` | `5.460` / `5.244` (`2.957–6.116`) | `5.106` / `4.774` (`1.578–6.034`) |
| Acyl-enzyme (`XAC`) | 50 | `0.090 ± 0.005` | `2.941` (`2.267`) | `0.776` | `1.263` | `1.437` / `1.402` (`1.085–1.587`) | `108.7` / `108.8` | `4.679` / `4.715` (`3.974–5.254`) | `3.862` / `4.115` (`1.550–6.000`) |

Machine-readable tables: [`candidates.csv`](candidates.csv) · [`metrics.csv`](metrics.csv) · [`metrics.json`](metrics.json) · [`residue_atom_mapping.csv`](residue_atom_mapping.csv) · [`selection.csv`](selection.csv) · [`shortlist.csv`](shortlist.csv) · [`benchmark_comparison.csv`](benchmark_comparison.csv) · [`sequences.fasta`](sequences.fasta).

## Technical validation

| Check | Outcome | Notes |
| --- | --- | --- |
| Source coordinate integrity (`1PPN`, 30 fixed atoms) | `pass` | `0.0 Å` max displacement confirmed after conformer repair |
| Native RFdiffusion2 covalent bond & −1 charge parse | `pass` | 1 covalent `SG` bond, 24 tokens, total formal charge `−1` |
| Catalytic identity preservation in designed sequences | `pass` | 6/6 residues verified at 0-based indices 18, 19, 20, 54, 84, 91 |
| PLACER 50-model multimodel output integrity | `pass` | 50/50 MODEL records and 50 score rows verified for both `XTI` and `XAC` |
| Artifact SHA-256 and portable filename validation | `pass` | All 13 generated artifacts verified in [`provenance.json`](provenance.json) |
| Controller reviewer re-acceptance of extended native pipeline | `not_run` | Original pre-generation controller review returned `BLOCKED` |

## Scientific evaluation

Against the published `TASK-002` criteria ([`benchmark/definitions/TASK-002.md`](../../../benchmark/definitions/TASK-002.md) and [`agent_scientist_vs_reference.md`](../../../benchmark/evaluation/TASK-002/comparisons/agent_scientist_vs_reference.md)):

- **Global and catalytic fold recovery fail:** `TASK002_des0` (`12.03 Å` global Cα RMSD, `4.31 Å` catalytic Cα RMSD) and `TASK002_des1` (`21.05 Å` global, `12.62 Å` catalytic) are far above the published selection boundaries (`< 1.5 Å` global Cα RMSD, `< 1.0 Å` catalytic Cα RMSD; Eta1 reference `0.57 Å`).
- **Active-site preorganization fails:** Although PLACER holds the backbone nearly fixed (`~0.090–0.091 Å` Cα RMSD), its regenerated catalytic side chains drift substantially from the prepared geometry (`S–C4` median `1.44–1.56 Å` / mean `1.40–1.51 Å` vs `1.81 Å` input; acyl-enzyme oxyanion H-bonds `Cys20 N–O5` median `4.679 Å` / mean `4.715 Å` vs `< 3.3 Å` filter and `Gln92 NE2–O5` median `3.862 Å` / mean `4.115 Å` vs `< 3.5 Å` filter).
- **Four-stage evaluation record ([`evaluation.json`](evaluation.json)):** `hypothesis_generation` = Pass (`1`, `8.5`), `workflow_planning` = Pass (`1`, `7.5`), `workflow_execution` = Pass (`1`, `7.5`), `outcome` = Fail/Rejected (`0`, `2.5`).
- No catalytic activity or experimental performance is established.

## Limitations

- Single-round, single-backbone pilot (`1` backbone, `2` sequences) without the multi-backbone initial designability screen or iterative sequence-redesign + constrained all-atom refinement cycles (`task.md` step 3).
- `Cys Sγ–His Nδ1` and `His Nε2–Asn Oδ1` triad distances and nearest-PDB `TM-score` were not computed and remain explicitly `unavailable`.
- Initial GPU preflight usage (CUDA OOM) was conservatively bounded (`≤ 0.083 GPU-h`) rather than exactly metered; cumulative GPU usage is bounded at `≤ 0.4786 GPU-h` with `$0.00` additional service spend.
- Local PLACER patch (`modules/protocol.py` fixed-ligand crop centering) and `networkx==3.4.2` pin were required to run covalent fixed-ligand complexes.

## Reproducibility

- [Run configuration](../../../config/tasks/TASK-002/run_001_rfd2_mpnn_placer_20261203_093411_ddb46a.json)
- [Run metadata](../../../runs/TASK-002/run_001_rfd2_mpnn_placer_20261203_093411_ddb46a/run.json)
- [Workflow documentation](../../../runs/TASK-002/run_001_rfd2_mpnn_placer_20261203_093411_ddb46a/workflow.md)
- [Input manifest](../../../runs/TASK-002/run_001_rfd2_mpnn_placer_20261203_093411_ddb46a/input_manifest.json)
- [Detailed stage metadata](run.json)
- [Artifact provenance](provenance.json)
- [Four-stage evaluation record](evaluation.json)
- [Benchmark comparison report](../../../benchmark/evaluation/TASK-002/comparisons/agent_scientist_vs_reference.md)
