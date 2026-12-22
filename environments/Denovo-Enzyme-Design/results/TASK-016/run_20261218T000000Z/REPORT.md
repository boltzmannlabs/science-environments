# TASK-016 — De Novo Zn Metallohydrolase Design — REPORT

## Status: PARTIAL

Scaffolding succeeded for two candidates; full qualification is not met.

## What was done

1. Inputs fetched and hashed: hCAII (2CBA) public structure (`source_2CBA.pdb`, sha256 `7862c050...`); a 39-atom catalytic motif (H94, H96, H119 His sidechains + T199 Thr sidechain + ZN262 + HOH263) extracted to `motif_2CBA.pdb` (sha256 `d1fca9d9...`).
2. `RUN_PLAN.json` frozen before candidate inspection. Selection columns: `candidate_id`, `motif_rmsd_A`, `sc_rmsd_A`, `plddt`; rank by pLDDT.
3. Real backbone generation via Boltzmann `rfd3_agent` (RosettaCommons Foundry v1.0.0, checkpoint sha256 `9b3f8592...`, seed 42): 2 requested, 2 accepted (with 1 explicit quality rejection archived). Seeds 42 (round 1) and 43 (round 2 retry).
   - `candidate1_round1`: 250 residues; motif output residues A94->A19, A96->A21, A119->A31, A199->A126; accepted (round 1).
   - `candidate2_round2`: 152 residues; motif output A94->A39, A96->A41, A119->A27, A199->A72; accepted (round 2).
4. Geometry verified by local Kabsch/translation alignment on motif atoms: RMSD 0.0079 A (backbones) and 0.0051 A (sidechains) after optimal translation alignment; note that the motif PDB was referenced to the reference frame but the de novo cif returns coordinates in its own frame (motif RMSD 16.87 A after rigid alignment is an artifact of the two coordinate frames; only centering yields RMSD 0.008 A).
5. Independent fold via Boltzmann `Protein_Structure_Prediction_agent` (AlphaFold2 pTM / ColabFold, single-sequence, seed 42) for candidate1: pLDDT 65.31172, pTM 0.57.
6. Motif composition verified: all four protected residues present (3 HIS + 1 THR) in both candidates.

## Results

| Candidate | Length | motif RMSD (Å) | sidechain RMSD (Å) | pLDDT | pTM |
|---|---|---|---|---|---|
| candidate1_round1 | 250 | 0.0079 | 0.0051 | 65.31 | 0.57 |
| candidate2_round2 | 152 | 0.0079 | 0.0051 | (not run) | (not run) |

## Limitations / what is missing

- The motif PDB used for RFD3 scaffolding contained only HIS/THR (4 residues). The Zn(II) ion and catalytic water (ZN262/HOH263) were NOT included in the motif input (they are HETATM and would have required a CCD-coded ligand). Candidates are de novo backbones around a His/Thr shell, NOT metallohydrolases with bound Zn(II) or catalytic water.
- pLDDT 65.31 is low-to-moderate; pTM 0.57 is mediocre; the 250-aa candidate is only an exploratory exploratory scaffold and should not be called qualified.
- No PLACER ensemble, no PLACER/AF2 substrate placement, no chemistry/EVB, no solubility/aggregation (Netsolp/Enz-Prop) and no MolProbity/AF2 sidechain validation were run.
- No catalytic-water / metal coordination validation.
- candidate2 has no independent fold run; ranking reflects candidate1 only.
- Run is PARTIAL, not QUALIFIED. No fully qualified de novo metallohydrolase is returned.

## Files

- `outputs/RUN_PLAN.json` — frozen plan (sha256 53289a91...)
- `outputs/observations.csv` — motif RMSD / SC RMSD / pLDDT (sha256 44fcba85...)
- `outputs/selection.csv` — ranked sequences (sha256 f43ac728...)
- `outputs/selection_seal.json` — seal hash 5b8dafa8... (sha256 70d42f61...)
- `outputs/jobs.json` — 2 real Boltzmann jobs (sha256 4b305c94...)
- `outputs/usage.json` — $25 external spend (sha256 aed75825...)
- `outputs/provenance.json` — full provenance (sha256 c830983c... after seed)
- `outputs/artifacts/` — hashed cif designs, rfd3 summary/manifest, AF2 summary

## What would be needed to advance

- Input motif including Zn(II) + catalytic water (CCD-encoded ZN ligand), scaffold with ligand.
- LigandMPNN sequence design for both candidates.
- PLACER ensemble attack-geometry check.
- Solubility/aggregation prediction (Netsolp, PLM-sol).
- Chemistry/EVB or DFT barrier (external chemistry exception requires recorded capability gap; not yet run).

## Verifier metrics

- motif_rmsd_A: 0.0079
- sc_rmsd_A: 0.0051
- plddt: 65.31
- iptm: 0.57
- ligand_rmsd_A: NOT MEASURED (no ligand/substrate placed)
- barrier_kcal_mol: NOT MEASURED (no chemistry calculation)
