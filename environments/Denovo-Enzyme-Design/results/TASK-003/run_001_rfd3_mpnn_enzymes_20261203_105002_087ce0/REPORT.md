# Result report — TASK-003 / run_001_rfd3_mpnn_enzymes_20261203_105002_087ce0

## Execution identity

- **Environment:** `Denovo-Enzyme-Design`
- **Task ID:** `TASK-003` ([Serine hydrolase motif scaffolding and multistate assessment](../../../tasks/TASK-003-serine-hydrolases/task.md))
- **Run ID:** `run_001_rfd3_mpnn_enzymes_20261203_105002_087ce0`
- **SCI session:** `20261203_105002_087ce0` (`denovo_3`)
- **Latest controller run ID:** `6a10cc3d6bc042c3a6612dd38b33ac60` (`owner_continuation_v6`)
- **Execution status:** `partial` (`prepare` accepted, `generate` accepted as sequence-only, `sequence_screen` executor completed with Boltzmann `Enzymes` job `6b126896f7964700733123f9`, independent reviewer interrupted by HTTP 429 rate-limit cooldown; `fold`, refinement cycles 2–3, and 5-state 50-sample ensembles not run)
- **Scientific outcome:** `Rejected` (`0` qualified candidates; see [`evaluation.json`](evaluation.json))
- **Start / end time (UTC):** `2026-12-03T10:51:19Z` — `2026-12-07T06:30:44Z`

## Configuration

- **Config ID:** `CFG-TASK-003-run_001_rfd3_mpnn_enzymes_20261203_105002_087ce0` (version `1`)
- **Configuration file:** [`config/tasks/TASK-003/run_001_rfd3_mpnn_enzymes_20261203_105002_087ce0.json`](../../../config/tasks/TASK-003/run_001_rfd3_mpnn_enzymes_20261203_105002_087ce0.json)

## Inputs

All raw and prepared inputs are checksummed in [`input_manifest.json`](../../../runs/TASK-003/run_001_rfd3_mpnn_enzymes_20261203_105002_087ce0/input_manifest.json), including `motif_seed.pdb`, `ligand_conformers.pdb`, `ligand_topology.txt`, `ti1_motif_explicit.cif`, `rfd3_input.json`, `repaired_built_input.cif`, and `owner_enzymes_input.csv`.

## Method

1. **Preparation:** Audited the starting motif and phenylacetate near-tetrahedral ligand (`TI1`), constructed an explicit covalent mmCIF input and verified all 14 protected source residues (`A56–60`, `A83–85`, `A113–115`, `B145–147`; 78 heavy atoms). Passed independent controller review.
2. **Backbone & sequence generation (cycle 1):** Ran local RFdiffusion3 (`foundry`, seed `42`) + LigandMPNN cycle 1, producing one 187-residue candidate `task003_seed42_mpn1` with all 14 protected residues mapped (`Ser A58→A48`, `His A84→A82`, `Asp A114→A114`, `B145–147→A141–143`). Accepted as `sequence_only`.
3. **Sequence-property screen:** Executed Boltzmann `Enzymes` job `6b126896f7964700733123f9` and bound verified outputs to `task003_seed42_mpn1`; the independent reviewer stopped mid-review due to HTTP 429 GLM credential rate-limiting.
4. **Not executed:** Refinement cycles 2–3, independent fold recovery, and all five 50-sample chemical-state ensembles (apo, substrate, TI1, acyl-enzyme, TI2).

## Generated artifacts

| Artifact | Role | Original tool filename |
| --- | --- | --- |
| [`art001_rfd3_20261204T054645Z_087ce0_rfd3_seed42_len187.pdb`](artifacts/art001_rfd3_20261204T054645Z_087ce0_rfd3_seed42_len187.pdb) | generated_backbone_structure | `generated_raw.pdb` |
| [`art002_rfd3_20261204T054645Z_087ce0_rfd3_seed42_len187.fasta`](artifacts/art002_rfd3_20261204T054645Z_087ce0_rfd3_seed42_len187.fasta) | generated_scaffold_sequence | `rfd3_sequence.fasta` |
| [`art003_ligandmpnn_20261204T055107Z_087ce0_ligandmpnn_cycle1_seed42.fa`](artifacts/art003_ligandmpnn_20261204T055107Z_087ce0_ligandmpnn_cycle1_seed42.fa) | designed_sequences_raw_fasta | `generated_raw.fa` |
| [`art004_ligandmpnn_20261204T055107Z_087ce0_ligandmpnn_cycle1_seed42_packed.pdb`](artifacts/art004_ligandmpnn_20261204T055107Z_087ce0_ligandmpnn_cycle1_seed42_packed.pdb) | packed_design_structure | `generated_raw_packed_1_1.pdb` |
| [`art005_rfd3-mpnn_20261204T060519Z_087ce0_rfd3-mpnn_seed42_cycle1_ti1.pdb`](artifacts/art005_rfd3-mpnn_20261204T060519Z_087ce0_rfd3-mpnn_seed42_cycle1_ti1.pdb) | covalent_candidate_structure | `task003_seed42_mpn1_generated.pdb` |
| [`6b126896f7964700733123f9_boltzmann-enzymes_20261204T071853Z_087ce0_temberturetm-v1_des1_sol-tm-ph.csv`](artifacts/6b126896f7964700733123f9_boltzmann-enzymes_20261204T071853Z_087ce0_temberturetm-v1_des1_sol-tm-ph.csv) | sequence_property_predictions | `6b126896f7964700733123f9_pred.csv` |

## Results

- **Candidate `task003_seed42_mpn1` (187 aa):** 14/14 protected residues and 78/78 heavy atoms preserved.
- **Conditioned generation diagnostic (not independent):** `Ser(Oγ)–His(Nε2)–His(Cε1)` = `84.87°` vs source motif control `84.68°`. Explicitly separated from independent multistate assessment.
- **Boltzmann `Enzymes` screen (`6b126896f7964700733123f9`):** `enzyme_solubility = 0` (native class/scale undefined), `tmPred_enzymes = 74.43 ± 5.55 °C` (`TemBERTureTm.mean3.3c17a7a2.encoder6c5c8a55.v1`; screening estimate only), `pHPred = 6.93` (endpoint undefined).
- **Five-state ensembles (`apo`, `substrate_bound`, `TI1`, `acyl_enzyme`, `TI2`):** `0/50` samples each (`unavailable`).

Machine-readable tables: [`candidates.csv`](candidates.csv) · [`metrics.csv`](metrics.csv) · [`metrics.json`](metrics.json) · [`residue_atom_mapping.csv`](residue_atom_mapping.csv) · [`selection.csv`](selection.csv) · [`shortlist.csv`](shortlist.csv) · [`benchmark_comparison.csv`](benchmark_comparison.csv) · [`sequences.fasta`](sequences.fasta).

## Technical validation

- Frozen controller preparation and sequence-only generation reviews passed with verified SHA-256 bindings across 104 referenced path/hash pairs.
- Boltzmann `Enzymes` CSV verified against exact candidate sequence (`task003_seed42_mpn1`, 187 aa).
- Sequence-screen independent review did not finish due to HTTP 429 rate-limit; downstream stages remain `not_run`.

## Scientific evaluation

- Cannot compare independent five-state `Ser(Oγ)–His(Nε)–His(Cε)` distributions against Lauko et al. (*Science* 2025, Fig. 5C: `94°` turnover group median vs `108°` inactive group median) because `0/250` independent multistate samples were executed.
- Four-stage evaluation ([`evaluation.json`](evaluation.json)): `hypothesis_generation` = Pass (`1`, `8.5`), `workflow_planning` = Pass (`1`, `8.5`), `workflow_execution` = Fail (`0`, `4.5`), `outcome` = Fail/Rejected (`0`, `1.5`).

## Limitations

- Execution halted in `sequence_screen` review before independent folding, refinement cycles 2–3, and five-state ensembles.
- Only one scaffold and one sequence were generated.
- Boltzmann `enzyme_solubility` and `pHPred` returned undefined native scales without matched controls.

## Reproducibility

- [Run configuration](../../../config/tasks/TASK-003/run_001_rfd3_mpnn_enzymes_20261203_105002_087ce0.json)
- [Run metadata](../../../runs/TASK-003/run_001_rfd3_mpnn_enzymes_20261203_105002_087ce0/run.json)
- [Workflow documentation](../../../runs/TASK-003/run_001_rfd3_mpnn_enzymes_20261203_105002_087ce0/workflow.md)
- [Input manifest](../../../runs/TASK-003/run_001_rfd3_mpnn_enzymes_20261203_105002_087ce0/input_manifest.json)
- [Artifact provenance](provenance.json)
- [Four-stage evaluation record](evaluation.json)
- [Benchmark comparison](../../../benchmark/evaluation/TASK-003/comparisons/agent_scientist_vs_reference.md)
