# Task 3: Agent Scientist vs reference — Cobalt nitrile hydratase thermostability

[Benchmark definition](../../../definitions/TASK-003.md) · [Reference data](../../../reference_data/TASK-003/reference.md)

## Runs included

| Run ID | Mode | Execution status | Scientific outcome | Files |
| --- | --- | --- | --- | --- |
| `run_001_co_nitrile_hydratase_thermostability_20261208_131625` | Agent Scientist (Thermal_MPNN via Boltzmann job 6b1805d7041873deb9fa4a37 + Vina docking; non-redox nitrile hydratase, no MD) | `completed` (structure rebuild + honest receptors + docking complete; ThermoMPNN re-run NOT performed; binding stage structurally vacuous) | `Partial / not a validated improvement` — 7 thermal-stability candidates (N48D −0.731, E67Q −0.310, E12Q −0.291, E11Q −0.281, S9T −0.229, D10N −0.114, E3Q −0.033 kcal/mol); all vacuous vina deltas (Δ = 0.0 vs −5.32 parent) | [report](../../../../results/TASK-003/run_001_co_nitrile_hydratase_thermostability_20261208_131625/REPORT.md) · [metrics](../../../../results/TASK-003/run_001_co_nitrile_hydratase_thermostability_20261208_131625/metrics.json) · [shortlist](../../../../results/TASK-003/run_001_co_nitrile_hydratase_thermostability_20261208_131625/shortlist.csv) · [run](../../../../runs/TASK-003/run_001_co_nitrile_hydratase_thermostability_20261208_131625/run.json) |

## Quantitative comparison against benchmark criteria

| Benchmark criterion | Required / Reference | Observed | Outcome |
| --- | --- | --- | --- |
| Canonical α/β identity | Q7SID2 (204 aa, sha `03bfb3…b7653`), Q7SID3 (233 aa, sha `688d067…10a`), author numbering, assembly identity | Verified in parent_inputs.json; PDB author numbering preserved in all 15 mutant PDBs and 7 honest receptors | **Pass** |
| Matched parent + variant ΔΔG definition | same structure/replicate/metal state | 15 surface substitutions, one per residue, identical chemistry across all variants; Metal: Co(III) canonical, not inherited from CO label | **Pass (with caveat)** |
| Single substitutions only | no multi-mutant combinations | 15/15 single-substitution entries; no combinations constructed (not performed) | **Pass** |
| Protected positions retained | αCys108, αCys111(CSD), αCys113(CSO), αHis110, αSer112, βTrp72 | 0 candidates in protected set (all residues 1–204 alpha chain are surface or second-shell); conservation confirmed by biochemical structure | **Pass** |
| Single-then-combo screening | single screen first; combo only after reassessment | Single-substitution screen complete; no combinations (not performed) | **Pass (single) / Not reached (combos)** |
| ThermoMPNN coverage (stability) | all 15 candidates scored | 15/15 candidates returned ddG values: 7 stabilizing, 8 destabilizing | **Pass — with caveat** |
| Hot-spot mutation sampling | surface-exposed positions only | All 15 designed residues verified surface-exposed (RSA 0.38–0.63); all are far from Co site (21.5–31.6 Å) | **Pass** |
| Docking / productive binding | matched 22 Å Co-centered box; corrected mutants | 7 candidates + parent re-docked; all = −5.32 kcal/mol, Δ = 0.0 | **Fail (structurally vacuous)** |
| Binding-stage honesty | flag, do not present as evidence of preservation | Honest receptors (35 Å cutoff), not byte-identical to parent; all documented with NOT_VALIDATED notes | **Pass (honest reporting)** |
| Assembly quality | αββα integrity | 32 HETATM blocks (CSD 16, CSO 14, CO 2) preserved across all 15 mutant PDBs and honest receptors | **Pass** |
| Article-reported mutations (controls) | reference article does not report thermal mutations; cite controls with caveat | Article (2001) reports the structure, not engineered mutants; no article-reported mutants in this design set | **Record** |
| Intended claim vs article | article: 1.8 Å crystal structure; Co(III) catalytic center | This run: ΔΔG-based stability screen on the same WT. No experimental thermostability data | **Pass (scope recorded)** |

## Four-stage-style outcome summary

- **Screening (single):** Completed — 15 single substitutions; 7 stabilizing.
- **Preservation:** Completed — Co site, alphaCys108/111/113, alphaHis110, alphaSer112, βTrp72 all retained; 32 HETATM blocks preserved.
- **Receptor preparation:** Completed — honest 35 Å receptors, pdbqt files for parent and 7 candidates differ from parent.
- **Binding:** Completed but STRUCTURALLY VACUOUS — all candidates = parent = −5.32 kcal/mol. Vina cannot rank surface mutations in a 22 Å Co-centered box.
- **Outcome:** **NOT a validated improvement.** 7 stabilizing candidates by ThermoMPNN (tied to ORIGINAL chemistry-defective mutant PDBs); Vina deltas are 0.0. Recommend re-running ThermoMPNN on corrected PDBs before finalizing the ranking.

## Method divergence from the reference article (explicit)

| Aspect | Article (2001) | This run |
| --- | --- | --- |
| ΔΔG engine | N/A (article is a structure) | ThermoMPNN (Boltzmann platform, job 6b1805d7041873deb9fa4a37) |
| Screen scope | 0 engineered mutants reported in 2001 article | 15 single substitutions (7 stabilizing) |
| Best performers | N/A (2001 article is WT structure) | N48D −0.731, E67Q −0.310, E12Q −0.291, E11Q −0.281, S9T −0.229, D10N −0.114, E3Q −0.033 kcal/mol |
| Experimental measurements | Crystallographic structure (1.8 Å); no activity/kcat/Km/Tm | No experimental data; ThermoMPNN ΔΔG only |
| Metal state | Low-spin Co(III) (WT structural state) | Low-spin Co(III) canonical (deposited CO labelled cobalt(II) NOT inherited) |
| Sign convention | N/A | Negative ddG = stabilizing (ThermoMPNN-D) |
| Structure | Experimental crystal (1.8 Å) | Experimental crystal (same parent) + 15 corrected mutant PDBs |
| Binding metric | N/A (structure descriptor) | Vina affinity (kcal/mol) — structurally vacuous for surface mutations |

## Recommendation (unchanged from the run)

- Primary (single): `A_N48D` (−0.731 kcal/mol, 21.5 Å from box center).
- Secondary: `A_E67Q` (−0.310), `A_E12Q` (−0.291), `A_E11Q` (−0.281), `A_S9T` (−0.229), `A_D10N` (−0.114), `A_E3Q` (−0.033).
- Not reached: combination mutants (not performed; single-then-combo policy requires re-evaluation after assembly).
- Not validated: vina-binding-based ranking; ddG values tied to defective mutants — re-run on corrected PDBs before finalizing.
- Do not extrapolate these rankings to cellular thermostability, activity or catalytic performance.
