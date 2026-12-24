# Report — task_021_foldx_5_0_evoef2_thermompnn_consensus_metr

## Objective
Site-saturation mutagenesis (SSM) consensus ΔΔG optimization on 5XJH (PETase, Ideonella sakaiensis).

## Honest gaps (read first)
- **FoldX 5.0 and EvoEF2 are unavailable.** Neither is in the Boltzmann catalog (checked `tool-contracts.v1.json`); neither is installed locally; `pip download EvoEF` failed (no distribution found). The task title says "FoldX + EvoEF2 + ThermoMPNN consensus" but only the ThermoMPNN-D leg can be executed honestly. The "consensus" is therefore single-method. No FoldX or EvoEF2 numbers are reported anywhere in this run. Do not interpret the consensus as a cross-method result.
- **6QGA not used.** 6QGA is a multi-chain 6-chain complex (~1000 residues/chain, ~6000 total). The SSM task target is a benchmark single-chain enzyme (task manifest example "5XJH or 6QGA"). 5XJH is single-chain (263 residues) and was chosen. 6QGA is reserved in the input manifest with hashes but unused in this run; this is disclosed, not assumed away.
- **Parent baseline ddG = 0.0 by construction** (WT defines zero). No experimental baseline is reported; no experimental activity/kinetics is reported; no catalytic-geometry measurement (no reaction template was supplied; catalytic-geometry tool requires user-defined template/binding JSONs which were not provided — left unused, not fabricated).
- **No candidate structure prediction** — ThermoMPNN-D scans the existing 5XJH structure, it does not build candidate PDBs. Candidate structures were not predicted. MolProbity was run on the parent (measured) only; candidate structure quality was not independently verified.
- **Parent MolProbity (parent only, measurement_only):** clashscore=0.0, ramachandran_favored=97.70%, rotamer_favored=98.09%, cablam_outlier=0.77%, rama_z_whole=2 (i.e. 2 outliers), bond_outliers=73, angle_outliers=18. Values are descriptive; MolProbity does not establish function.

## Workflow stages executed

1. **Prepare** — parent bundle frozen in RUN_PLAN.json with SHA-256 of inputs; 5XJH chain A (263 core residues, PDB residue range 30-292); protected features: catalytic triad SER160/ASP206/HIS237 and disulfide cysteines 203/239/273/289; split isolation preserved; no reference_data accessed.

2. **Parent baseline** — parent is WT (ddG = 0.0 by construction); MolProbity measurement-only run on 5XJH.pdb returned candidate_summary.csv (see above).

3. **Generate / Screen (round 1)** — ThermoMPNN-D single-mutation SSM scan on 5XJH chain A (job 6b2110d004059b148e1339a4, mode=single, threshold=5.0, batch_size=256): 5260 mutations scored; 42 mutations with ddG <= -0.5 excluding protected positions. Top singles by ddG: G254I (-1.3465), N225T (-1.1024), Q127L (-1.0774), E231L (-1.0128), K253L (-0.9717).

4. **Revise (round 2, results-driven)** — additive double-mutation scan on the 5XJH structure with 5.0 Å CA-CA distance cutoff and 5.0 kcal/mol threshold (job 6b2111c0a6f01cd1d497310d, mode=additive): 128,870 double-mutant pairs scored. After excluding protected positions, best pairs: K253L:G254I (-2.3183, 3.75 Å), E231L:D283L (-1.6254, 4.98 Å), S124A:Q127L (-1.5224, 4.97 Å), G254I:V255I (-1.3198, 3.74 Å), K253I:G254I (-1.5876, 3.75 Å), KA253L:GA254C (-1.7751, 3.75 Å).

5. **Seal** — selection.csv (top 5 unique candidates, parent excluded) sealed with selection_seal.json before any independent evaluation. Seal hash: 449c39e000c6f129117cf6899cb5a0b7748b9c7ad1de338fbdcd4edb82c08403.

## Numerical findings (ThermoMPNN-D, kcal/mol, lower = stabilizing)

| Rank | Candidate | ddG (kcal/mol) | Round |
|------|-----------|----------------|-------|
| 1 | K253L:G254I | -2.3183 | 2 |
| 2 | E231L:D283L | -1.6254 | 2 |
| 3 | S124A:Q127L | -1.5224 | 2 |
| 4 | G254I | -1.3465 | 1 |
| 5 | G254I:V255I | -1.3198 | 2 |

All 5 selected candidates are mutation pairs or singles each at non-protected positions (no catalytic-triad, no disulfide-cys mutation), verified by reconstruction from the 5XJH parent sequence. Each candidate has a unique sequence SHA-256 (see selection.csv). No duplicate sequences; parent excluded from selection.

## Caveats / trade-offs
- ThermoMPNN-D predictions are trained to estimate ΔΔG from a single PDB structure; they are model scores, not experimental ΔG measurements. A favorable score is not evidence of improved experimental activity or catalysis.
- Single-mutation predictions (round 1) are additive only in the sense that ThermoMPNN-D single mode scans one mutation at a time; double-mutant predictions (round 2) are the directly measured epistatic/additive values.
- The additive scan includes the parent-wildtype-pair degenerate case; the selected pairs are all non-degenerate.
- MolProbity quality is measured on the parent structure; candidate structures were not predicted and therefore not re-validated.

## Unresolved / missing
- FoldX 5.0 and EvoEF2 unavailable — honestly reported, not fabricated.
- Candidate structures were not predicted (no Structure Prediction / Protenix job was submitted). Honestly noted.
- 6QGA unused.
- No private experimental validation.
- Catalytic-geometry assessment not executed (no reaction template provided).
- Temperature/enthalpy-entropy decomposition unavailable.

## Jobs and usage
See jobs.json (4 attempts) and usage.json. One NFS-failed attempt (6b1fcfa99ffb409154934454) retained as unresolved; not resubmitted silently. 3 successful jobs (2 ThermoMPNN-D scans + 1 MolProbity). Total platform billing ~3.0 USD (~1 per paid job).
