# Task 4: Agent Scientist vs reference — Zinc carbonic anhydrase stability

[Benchmark definition](../../../definitions/TASK-004.md) · [Reference data](../../../reference_data/TASK-004/reference.md)

## Runs included

| Run ID | Mode | Execution status | Scientific outcome | Files |
| --- | --- | --- | --- | --- |
| `run_001_ca_zn_ddg_20261208_1330` | Agent Scientist (Boltzmann/ThermoMPNN_agent parent saturation scan + epistatic double-mutant scan) | `completed` (single-mutant screen + double-mutant scan both returned) | `Stability-ranked shortlist` — best single A_N216D (−0.665 kcal/mol), best double PA183L:GA184C (−2.015 kcal/mol, 3.84 Å); 41 eligible singles; 29,060 safe stabilizing doubles | [report](../../../../results/TASK-004/run_001_ca_zn_ddg_20261208_1330/REPORT.md) · [metrics](../../../../results/TASK-004/run_001_ca_zn_ddg_20261208_1330/metrics.json) · [shortlist](../../../../results/TASK-004/run_001_ca_zn_ddg_20261208_1330/shortlist.csv) · [doubles_rank](../../../../results/TASK-004/run_001_ca_zn_ddg_20261208_1330/artifacts/art919_thermompnn_20261217T052536Z_ca-zn-ddg_ca-zn-ddg_doubles_rank.csv) · [benchmark](../../../../results/TASK-004/run_001_ca_zn_ddg_20261208_1330/benchmark_comparison.csv) |

## Quantitative comparison against benchmark criteria

| Benchmark criterion | Required / Reference | Observed | Outcome |
| --- | --- | --- | --- |
| Canonical parent identity | `WP_084275285.1` (249 aa, SHA-256 `6de8cc…92eba`) | Verified; precursor-to-mature boundary recorded (signal peptide 1–29; mature starts at 30) | **Pass** |
| Structure template | 6EKI chain A renumbered to WP positions 30–249 | 219 residues; 1 gap at WP 168 (D168 not in template); 6EKI is 53.9% identity | **Pass (with caveat)** |
| Zn-site retention | 3 Zn ligands (H115/H117/H134) + catalytic water | H115 2.18 Å, H117 2.08 Å, H134 2.11 Å, HOH 2.95 Å; all retained | **Pass** |
| Protected positions | Zn ligands, proton shuttle H90, catalytic pocket (N88/K138/Y144), CO₂ pocket (V209/W211), R210 (interface hotspot) | 15 protected positions defined; 0 designed variants in this set | **Pass** |
| Single-substitution screen coverage | saturation screen at editable positions | 204 designed positions × 19 subs = 3,876 single substitutions scored (4,400 rows incl. 219 self-subs, 1 gap at 168) | **Pass** |
| Self-substitution controls | all = 0.0 | 10/10 = 0.0 kcal/mol | **Pass** |
| Random controls | mean ~+1.1 | mean +1.130, median +1.141, 5th pct −0.318, 95th pct +2.920 | **Pass (expectation)** |
| Position 168 (D168) exclusion | not evaluable from this template | Recorded as gap; paper D168K cannot be evaluated from this structure | **Pass (recorded, not silently dropped)** |
| Single mutations (top-5) | C52A, F109Y, E143Q, M63L, N216D (best), C205A | All eligible, stabilizing; none are paper-reported variants | **Pass** |
| Double-mutant scan | rebuilt-and-reassessed combinations | Epistatic scan, distance 6.0 Å, threshold 2.0; 146,725 safe pairs; 29,060 stabilizing; top = PA183L:GA184C (−2.015) | **Pass (structural-geometry prediction only)** |
| Paper-reported mutations (controls) | exclude from design, label as controls | Paper mutants A159F/A159D/D168K/D168P/D197L/D197E/R210L/R210K/N88K/N88H/K138L/Y144X/N88K_R210L NOT evaluated as designed variants; only as reference controls | **Record (reference data not used as designed candidates)** |
| Dimer integrity / interface | 4-fold biological assembly | 6EKI 6-chain is crystal-packing (A-C, D-F, B-F, C-E); no biological dimer definition; SWISS-MODEL dimer not run | **Not reached — recorded** |
| Replicate measurements | n≥2 | Single run per scan | **Partial — n=1 recorded** |
| Top-5-single combinations | require compatibility | Top-5 singles (N216D, F109Y, C52A, E143Q, M63L) span >7 Å Cα-Cα; no top-5 pair qualifies within the 6 Å epistatic window | **Partial — no top-5 pair within window** |

## Four-stage-style outcome summary

- **Screening (single):** Completed — 204 designed singles, 41 eligible stabilizing candidates (ΔΔG < 0, ≤−0.665 kcal/mol at A_N216D).
- **Screening (double):** Completed — 146,725 safe pairs; 29,060 stabilizing; top PA183L:GA184C (−2.015 kcal/mol, 3.84 Å).
- **Preservation:** Completed — Zn site, catalytic water, protected positions all preserved; 1 gap at WP 168 recorded.
- **Outcome:** **Stability-ranked shortlist, not a validated/demonstrated improvement.** Report carries n=1 caveats, 53.9% identity template and crystal-packing dimer caveats.

## Method divergence from the reference article (explicit)

| Aspect | Article (2024) | This run |
| --- | --- | --- |
| ΔΔG engine | DEEPDDG (neural network) | ThermoMPNN-D (Boltzmann platform, epistatic mode) |
| Dimer | SWISS-MODEL-modeled dimer | Single-chain template (6EKI chain A renumbered) — no dimer assembly |
| Screen scope | 13 single mutations, hand-selected then assessed + MD analysis | Saturation scan at all editable positions (204 singles) + epistatic double scan |
| Article-reported best | D168K / R210L / A159F / N88K_R210L (activity + thermostability) | A_N216D / A_F109Y / A_C52A / A_E143Q / A_M63L (stability only); PA183L:GA184C (double) |
| Experimental measurements | Activity assays (Wilbur-Anderson), thermostability, MD, RMSD, RMSF, hydrogen bonds | No experimental data; no MD; no RMSD/RMSF analysis |
| Dimer interface | Hotspot R210 (interface) + V209/W211 (pocket) | Interface protection recorded; no native dimer structure constructed |
| Sign convention | Positive ΔΔG = stabilizing (DEEPDDG) | Negative ddG = stabilizing (ThermoMPNN-D) — INVERTED, not comparable in magnitude |

## Recommendation (unchanged from the run)

- Primary (single): `A_N216D` (N216D, −0.665 kcal/mol).
- Primary (double): `PA183L:GA184C` (−2.015 kcal/mol, 3.84 Å) — the strongest safe epistatic pair.
- Do not extrapolate these rankings to cellular thermostability or catalytic activity. The article's own reported best candidates (D168K, R210L, A159F) are not predicted to be stabilizing (single-substitution) by the ThermoMPNN scan, but were not assessed for the gap-excluded WP 168 position (D168K gap) or interactive doubles.
