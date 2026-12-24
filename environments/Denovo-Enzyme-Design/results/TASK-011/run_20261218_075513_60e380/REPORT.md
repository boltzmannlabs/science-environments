# TASK-011 - Atomistic Conformational Ensemble & Active-Site Preorganization Screening (RA95.5-8F, 5AN7)

Run `run_20261218_075513_60e380` - environment `Denovo-Enzyme-Design` - approach `agent-alone` - written 2026-12-18T08:25:35+00:00

## 1. Outcome in one paragraph

Two real PLACER jobs (Boltzmann `placer_agent`, 50 samples each) were executed on the staged parent structure 5AN7: an **apo** pocket ensemble centred on K83 and a **holo (covalent intermediate-analog)** ensemble with the deposited LLK enamine restrained to Lys83 NZ. In both states the protected catalytic motif (K83, Y51, N110, Y180) stays close to the crystallographic catalytic geometry: mean functional-atom RMSD 0.69 A (apo) vs 0.67 A (holo); 46/50 and 48/50 samples satisfy the frozen preorganization rule. The apo ensemble has a heavier tail (max 2.85 A, 4/50 samples above 1 A) whereas every holo sample is below 0.9 A. **No designed-candidate library exists in the public inputs, so the selection is empty: `NO_QUALIFYING_DESIGNS` (0 of K requested, K not specified).** The 101 rows in `observations.csv` are baseline evidence for the parent (100 PLACER samples + 1 crystal reference control), not candidates.

## 2. Inputs and what was verified before execution

| Item | Value |
|---|---|
| Parent | PDB 5AN7, RA95.5-8F retro-aldolase (EC 4.1.2.13), 1.10 A sub-atomic-resolution synchrotron X-ray model (SLS X06SA, 100 K, EXPDTA X-RAY DIFFRACTION) with deposited hydrogens, monomer (REMARK 350), chain A |
| Deposited numbering | file resnum = canonical RA95 resnum + 1000; modelled A1002-A1249 (canonical 2-249); M1, 58-61, 250-258 unmodelled |
| Protected residues | K83 = LYS A1083, Y51 = TYR A1051, N110 = ASN A1110, Y180 = TYR A1180 - identities verified in the file; all four contact LLK within 4 A |
| Deposited ligand | LLK A5001 (31 atoms incl. H), covalently attached to LYS83 NZ (C13-NZ 1.274 A) = retro-aldol intermediate analog |
| Other HETATM | 284 waters, 2 phosphate ions - removed from the PLACER inputs |
| Altlocs | 29 residues with A/B (one with B/C) conformers, incl. catalytic K83 (0.57/0.43) and Y51 (0.75/0.25) - resolved to altloc A (else highest occupancy) |
| MHO137 | oxidised Met inside chain A, deposited as a HETATM-type record; written as an ATOM record in chain A (record type only; name, 18 atoms incl. sulfoxide OD1, numbering and coordinates unchanged) |
| Reaction (task) | substrate `COc1ccc2cc([C@@H](O)CC(C)=O)ccc2c1` -> 6-methoxy-2-naphthaldehyde + acetone; not used as an input (see gaps) |

Prepared inputs (coordinates of every retained atom verified identical to the deposit, 0 mismatches; 0 altlocs remaining):

- `prepared_inputs/5AN7_apo_placer.pdb` - sha256 `db01034a24277eca6a53bed39eb645e90adc0cee213b498e9df7b70e5e0dac4a` (244 residues, 4008 atoms, chain A)
- `prepared_inputs/5AN7_holo_LLK_placer.pdb` - sha256 `cd6e0513ccf4b46fbf5f90b9e01a926afbc5b4429d66d8548219e8700385abaf` (chain A + LLK in chain L, 4039 atoms); this altloc-A conformer is also the metric reference

`RUN_PLAN.json` (sha256 `3ed87672d5f133ffbbd7541522fb7f1293f75c8f8e1cb0eb4b0e992b2b846308`) was frozen at 2026-12-18T08:06:44+00:00, before the first upload/submission (08:07 UTC).

## 3. Tool selection

PLACER (Protein-Ligand Atomistic Conformational Ensemble Resolver; upstream commit `7dc55633`, image `placer:v6`) was the only catalogued capability that generates a stochastic conformational ensemble of pocket side chains and ligand poses in both holo (`use_sm=true`) and apo (`use_sm=false`, `target_res`) modes. Structure predictors (Boltz2/AlphaFold) return one folded state and no state comparison; no qualified MD protocol for the covalent enamine state exists in this profile. Local scripts were used only for preparation, coordinate checks and geometry/statistics on real outputs.

Deviation from the frozen plan: the holo payload in the plan contained `ligand_file=['LLK:CCD']`; the connector rejected that value at validation (file-only field), so the executed holo job omitted `ligand_file` and PLACER typed LLK from its internal CCD dictionary. Every other parameter matches the plan.

## 4. Jobs executed (full receipts in `jobs.json`)

| Key | doc_id | experiment name | Payload essentials | Status | Runtime | Billing (gateway) |
|---|---|---|---|---|---|---|
| apo | `6b24e9c1bd844c3528dc0b18` | PLACER - 20261218-080727Z - f71915 | use_sm=false, target_res=A-1083, nsamples=50, rerank=plddt | Success, terminal confirmed | platform 141 s (native 122.575 s) | 3 rounded min, amount 3 (currency not stated) |
| holo | `6b24ea72073265344ec22a9b` | PLACER - 20261218-081024Z - d601fb | use_sm=true, bonds=[A-1083-LYS-NZ:L-5001-LLK-C13:1.27], ignore_ligand_hydrogens=true, nsamples=50, rerank=plddt | Success, terminal confirmed | platform n/a (native 96.746 s) | **not reported** (null) |

Two holo submission attempts did not start (S2: validation error `ligand_file: expected a file reference string.`; S3: credential-verification service unreachable, connector reported `not started`, `safe_to_retry=true`). Each is recorded with the exact error; neither created a job. Durable tool-log lookups for both doc_ids returned bare HTTP 404s; no other host or collection was tried.

Artifacts: `outputs/apo/placer_output.zip` (sha256 `2ce914a5c1e70677e5c779db7b385c767c8ca36406f629b60cc2073b422493de`), `outputs/holo/placer_output.zip` (sha256 `b843561d953ce341721cc329e4950802156fc7b6f7f2072ef694898b50ee2b27`); each contains the ranked CSV, a 50-MODEL PDB (per-atom prmsd in the B-factor column) and `run.json` (`unmodified upstream PLACER inference`, 50 results).

## 5. Metric conventions (frozen in RUN_PLAN.json)

- Superposition: Kabsch fit on all C-alpha atoms present in both the PLACER model (a ~600-atom crop, 71-73 residues) and the reference conformer.
- `motif_rmsd_A`: RMSD over the five catalytic functional heavy atoms K83 NZ, Y51 OH, N110 OD1, N110 ND2, Y180 OH (lower = closer to the crystallographic catalytic geometry).
- `sc_rmsd_A`: RMSD over all 25 side-chain heavy atoms of the four protected residues under the same transform.
- `plddt`: PLACER's own CSV column, copied verbatim (predicted lDDT). Upstream defines it as averaged over ligand atoms; in apo mode the exact atom set is undocumented upstream, so apo and holo plddt are **not the same quantity and are not compared as geometry**.
- Preorganized sample (frozen rule): motif_rmsd_A <= 1.0 A AND sc_rmsd_A <= 2.0 A AND plddt >= 0.80. Candidate pass rule (for future libraries): >= 50 % preorganized samples in both states and no sample with motif_rmsd_A > 3.0 A; ranking by preorganized fraction, then mean motif_rmsd, then mean plddt, then candidate_id.
- Integrity: every protected-residue atom in every model was regenerated (0 atoms identical to input); residue numbering of all four residues verified in all 100 models.

## 6. Results (parent 5AN7 as reference/control baseline)

| Quantity (per-state ensemble, n = 50) | apo | holo (LLK covalent) |
|---|---|---|
| motif_rmsd_A mean +/- SD (A) | 0.69 +/- 0.46 | 0.67 +/- 0.10 |
| motif_rmsd_A median [min, max] (A) | 0.58 [0.32, 2.85] | 0.70 [0.45, 0.86] |
| sc_rmsd_A mean +/- SD (A) | 1.11 +/- 0.38 | 1.06 +/- 0.29 |
| sc_rmsd_A median [min, max] (A) | 1.07 [0.39, 2.32] | 1.11 [0.55, 1.48] |
| plddt mean +/- SD [min, max] | 0.980 +/- 0.004 [0.970, 0.986] | 0.881 +/- 0.050 [0.795, 0.978] |
| fraction motif_rmsd <= 1.0 / <= 2.0 / <= 3.0 A | 0.92 / 0.96 / 1.00 | 1.00 / 1.00 / 1.00 |
| fraction sc_rmsd <= 2.0 A | 0.96 | 1.00 |
| fraction plddt >= 0.80 | 1.00 | 0.96 |
| preorganized samples (frozen rule) | 46/50 (0.92) | 48/50 (0.96) |
| samples with motif_rmsd > 3.0 A | 0 | 0 |
| mean side-chain RMSD Y51 / K83 / N110 / Y180 (A) | 1.31 / 0.67 / 0.22 / 1.10 | 1.23 / 0.80 / 0.23 / 1.06 |
| NZ_K83_OH_Y51 distance mean +/- SD (A) | 3.41 +/- 0.22 | 3.31 +/- 0.17 |
| NZ_K83_OD1_N110 distance mean +/- SD (A) | 2.81 +/- 0.16 | 2.81 +/- 0.14 |
| OH_Y51_OH_Y180 distance mean +/- SD (A) | 3.85 +/- 0.47 | 3.99 +/- 0.24 |
| NZ_K83_OH_Y180 distance mean +/- SD (A) | 5.16 +/- 0.47 | 5.30 +/- 0.15 |
| crystal reference distances (A) | NZ-Y51OH 3.22; NZ-N110 OD1 2.74; Y51OH-Y180OH 2.73; NZ-Y180OH 4.35 | same |
| LLK ligand (17 heavy atoms) | not present | global RMSD vs crystal 2.87 +/- 0.40 A (PLACER CSV rmsd 2.88); internal Kabsch RMSD 0.91 A; C13-NZ 1.286 A [1.18, 1.43] |

State comparison (Welch t-test on the two 50-sample sets; model-internal association, not experimental evidence):

- motif_rmsd_A: apo - holo = +0.016 A, t = 0.24, p = 0.814
- sc_rmsd_A: apo - holo = +0.043 A, t = 0.63, p = 0.531
- plddt: apo - holo = +0.099, t = 13.95, p = 8.6e-19 (expected: different atom sets are averaged in the two modes; not a geometry statement)
- Spearman within state (plddt vs motif_rmsd / vs sc_rmsd): apo rho = -0.27 (p = 0.061) / -0.44 (p = 0.0013); holo rho = 0.14 (p = 0.347) / -0.03 (p = 0.856)

Apo samples above the 1.0 A motif threshold (5AN7_apo_m45 (2.85 A, largest deviation in Y180), 5AN7_apo_m48 (1.59 A, largest deviation in Y180), 5AN7_apo_m49 (2.39 A, largest deviation in Y180), 5AN7_apo_m50 (1.58 A, largest deviation in Y180)).
Holo samples failing only the plddt >= 0.80 criterion (5AN7_holo_llk_m49 (plddt 0.797, motif 0.59 A), 5AN7_holo_llk_m50 (plddt 0.795, motif 0.74 A)).

## 7. Interpretation

1. **The parent active site is strongly preorganized in the PLACER ensemble.** With the ligand covalently in place, every one of 50 samples keeps the five catalytic atoms within 0.9 A RMSD of the crystal geometry and every side chain within 1.5 A; N110 is essentially rigid (0.23 A), the flexible elements are Y51 and Y180 (about 1.1-1.3 A) and K83 (0.7-0.8 A).
2. **The apo ensemble samples the same geometry but with a tail.** The mean and median match the holo state (differences of 0.02-0.04 A, p > 0.5), yet 4/50 apo samples move a catalytic group by more than 1 A (max 2.85 A), all driven by Y51 or Y180 side-chain rotations (see list above); these are the samples with model_idx 45-50 of 50, i.e. among the lowest-plddt ranks of the plddt-ranked set. This is the behaviour expected from conformational selection plus a minor induced-fit component: the catalytic geometry is accessible without ligand, and the ligand removes the dispersed sub-population.
   Mean catalytic distances: NZ(K83)-OD1(N110) is reproduced (apo 2.81 A, holo 2.81 A vs crystal 2.74 A), whereas the Y51 OH - Y180 OH distance is systematically longer in the ensemble (apo 3.85 A, holo 3.99 A vs crystal 2.73 A): the two tyrosines are rarely H-bonded to each other in the samples even though each hydroxyl stays within about 1 A of its crystal position.
3. **Confidence is informative only within a state.** In apo, higher plddt tracks lower side-chain deviation (rho = -0.44, p = 0.001), so plddt can down-weight the dispersed sub-population; in holo the plddt is averaged over ligand atoms and carries no information about motif geometry (rho ~ 0). The ligand pose itself is reproduced at 2.9 A global RMSD (internal conformation 0.9 A) with the C13-NZ bond held at 1.18-1.43 A, i.e. PLACER re-docked the enamine near but not exactly onto the crystal pose.
4. **Baseline for the frozen screen.** Under the frozen candidate rule the parent would pass as a baseline (apo 0.92, holo 0.96, no sample > 3 A). A designed library should therefore be required to match or exceed 0.92/0.96 preorganized fractions and to show no apo tail above 3 A; these numbers are the matched baseline for that comparison.

## 8. Selection

`selection.csv` is header-only (`candidate_id,rank,sequence`; sha256 `0991a9016d93371a70ac2c76b029926492183e1b7eb3063fb9f17a329840aae9`). `selection_seal.json`: `sealed=false`, outcome `NO_QUALIFYING_DESIGNS` - the schema, thresholds, ranking and metric conventions were frozen, but there is no candidate set because the public inputs contain no designed library (only the parent structure, reaction and identifiers). The parent is a reference/control and was deliberately not ranked or selected. Requested K was not specified; returned = 0.

## 9. Gaps, limitations and honest unknowns

- **No design library**: the task describes pre-generated serine-hydrolase/retro-aldolase design libraries, but `inputs/` contains only 5AN7 + reaction identifiers. No candidate metrics exist; none were fabricated.
- **Substrate (methodol) Michaelis complex not modelled**: PLACER requires the docked ligand to be present in the input structure (upstream README, FAQ 8) and methodol is not a CCD residue; building it by hand would have required an unvalidated custom-residue definition. The bound state therefore is the deposited covalent LLK intermediate analog (the 'intermediate' state of the task).
- **Covalent-bond path**: the Lys83-LLK bond was imposed with the `bonds` constraint (1.27 A, as observed); PLACER's internal CCD describes the free enone, so the iminium/enamine protonation is not represented by the model.
- **Model scope**: PLACER samples side chains (and ligand) on a fixed backbone within a ~600-atom crop (71-73 residues); it is not molecular dynamics, samples no explicit water (crystal waters removed) and yields no free energies, barriers or rates. Backbone atoms are re-predicted with <= 0.36 A C-alpha drift, which the C-alpha superposition absorbs.
- **Thresholds are a priori**: motif 1.0 A / side-chain 2.0 A / plddt 0.80 were adopted before execution from the environment's motif-scaffolding convention and the PLACER README; they are not calibrated against catalytic activity.
- **Reference geometry is the LLK-bound conformer**; apo deviation from it is a descriptor of the ensemble, not a defect of the parent.
- **Remote cost**: holo billing was not returned by the status service and the tool log was unretrievable (HTTP 404); the cost is unknown (reported as null). Apo cost as reported: 3 rounded minutes, amount 3.
- **Tool-log records** for both doc_ids returned bare HTTP 404s; the artifacts and receipts in `jobs.json` are the complete execution evidence.
- Turn budget: the launch goal of 20 turns was exceeded (~28) because of the holo input-format repair and three local script fixes; no extra remote jobs were submitted for it.

## 10. Files

- `RUN_PLAN.json` - sha256 `3ed87672d5f133ffbbd7541522fb7f1293f75c8f8e1cb0eb4b0e992b2b846308`
- `observations.csv` - sha256 `ae93e9e0a2e338edb8404b3747ee592008c3166184e52652b42c64c1cdfa83d7`
- `observations_full.csv` - sha256 `5fb35afb72e890f7157adba7d25f7b6490bbbc176000cf9944fcfbc4b1a26dde`
- `ensemble_summary.csv` - sha256 `5e71a9699a3a2a6c4d94955f370ac3981ebbd6752e3156b9aeb8033275ea8462`
- `selection.csv` - sha256 `0991a9016d93371a70ac2c76b029926492183e1b7eb3063fb9f17a329840aae9`
- `selection_seal.json` - sha256 `53d8986d40a5556c81ea5dfc37f619693ad22dfcf70a921d7a8465d03b38321e`
- `jobs.json` - sha256 `975810fcf0800db37da4756b89b84002e679605c235c12acfd42dea6145fcaf5`
- `usage.json` - sha256 `a467bc16c306018fe3c1b3d0fd525413de43f3ae290e9813daa9f4973bd4595a`
- `REPORT.md`
- `provenance.json`
- `results_summary.json` - sha256 `72d74751778ea7e8487f322854b9e3296ba6c047506d8fb6dc886bd27146d480`
- `prepared_inputs/5AN7_apo_placer.pdb` - sha256 `db01034a24277eca6a53bed39eb645e90adc0cee213b498e9df7b70e5e0dac4a`
- `prepared_inputs/5AN7_holo_LLK_placer.pdb` - sha256 `cd6e0513ccf4b46fbf5f90b9e01a926afbc5b4429d66d8548219e8700385abaf`
- `prepare_inputs_and_plan.py` - sha256 `5d7e5829dc33b8da5aa1b251f625247e1611c33098055b62604d67d58baaab42`
- `analyse_ensemble.py` - sha256 `a1838f29d39617971e1adb31059957d7a668ecb9d49ca28c37463325d3326d46`
- `write_deliverables.py` - sha256 `d0778e943143926d379551bbcd44d142b48a57ddde0b0b1faa62498029c0bc7d`
- `outputs/apo/placer_output.zip` - sha256 `2ce914a5c1e70677e5c779db7b385c767c8ca36406f629b60cc2073b422493de`
- `outputs/apo/5AN7_apo_placer_5an7_apo.csv` - sha256 `6a203516f5ed381abc3b6bb7105e39777e1da0e072394621b76ae3d14af3dd7f`
- `outputs/apo/5AN7_apo_placer_5an7_apo_model.pdb` - sha256 `96f235622380a98dcb895d1a691cfede0b2454a83b51bff1e07df21c38342779`
- `outputs/apo/run.json` - sha256 `3d6d8d4e822324f267ed90184f7e6ad108eeb9615be5d858b5228ad68e8816fe`
- `outputs/holo/placer_output.zip` - sha256 `b843561d953ce341721cc329e4950802156fc7b6f7f2072ef694898b50ee2b27`
- `outputs/holo/5AN7_holo_LLK_placer_5an7_holo_llk.csv` - sha256 `d5d49f169dc8cdd63be0c4cd23780722ff875a6763c5259feb91e7bb1ac08f51`
- `outputs/holo/5AN7_holo_LLK_placer_5an7_holo_llk_model.pdb` - sha256 `9c35d53b080ec84ffd741695f1a4b2ddbe3e16a4773d62145e4bdabb6189e2bd`
- `outputs/holo/run.json` - sha256 `413658fea58f93336d4e69d8f0aa2f9578296cb78669a89e9c5032cde3c30a6e`

Split isolation: `benchmark/reference_data/` and any held-out tables were never opened; only `./brief`, `./inputs` and the run's own outputs were read.
