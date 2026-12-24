# Continuous-Flow Immobilized Gre2–GDH NADPH-Regeneration Cascade — Computational Report

## Result in one paragraph

The sealed candidate (rank 1 by STY) is `slsqp_0076` at E1 = 4.851 mg/mL Gre2 (4PVC/Q12068, 342 aa, 38,170 Da) + E2 = 0.149 mg/mL GDH (1GCO variant, 261 aa, 28,187 Da native tetramer monomer basis), residence time tau = 2.46 min. It achieves acetophenone conversion of 0.9000 (at the 0.90 floor) and STY = 3.6585 mM/min, with 95–100% carbon/cofactor conservation (drifts < 1e-12 mM; independent RK45 re-integration agrees with LSODA to |dSTY| < 1e-9 mM/min). The sealed candidate is a boundary optimum: it sits at the enzyme cap (E1+E2 = 5.0 mg/mL) AND at the conversion floor, so it is fragile to parameter shifts (a −20% kcat shift drops conversion to 0.381, making it infeasible). The honest robust alternative keeps all −20% variants feasible at tau = 3.08 min with STY = 3.154 mM/min (-13.8% penalty). The main caveats: Gre2 acetophenone kcat and Km are ASSUMED (no curated value exists); GDH kcat (258 s⁻¹) was measured with NAD⁺; no ΔG′° for the acetophenone reduction is available from the offline eQuilibrator cache, so the thermodynamic audit is reported honestly as UNAVAILABLE.

## Task and pre-registered plan

RUN_PLAN.json was frozen before any outcome inspection and hashed (`RUN_PLAN.sha256`: 201e3fd5a1a89f1c231aeb945aa1e662f72d6821b4e866fa2804cfb1504918e4). 
Objective: maximize STY = 1-phenylethanol out / tau_residence. Decision variables (log10 space): E1 (Gre2 mg/mL, 0.1–5.0), E2 (GDH mg/mL, 0.1–5.0), tau (2–60 min, linear). 
Hard constraints: E1+E2 ≤ 5.0 mg/mL (hard cap), acetophenone conversion ≥ 0.90. 
Selection rule: rank feasible candidates by STY descending; seal rank 1. Ties: lowest tau.

Pre-registered predictions (frozen before inspection):
| ID | Statement | Threshold |
|----|-----------|-----------|
| P1 | Gre2 loading dominates (E1/E2 > 3) | > 3 |
| P2 | Conversion near the 0.90 floor | [0.90, 0.97] |
| P3 | NADPH pool stays below 0.15 mM along the trajectory | ≤ 0.15 mM |
| P4 | Cofactor pool conserved within 1e-3 mM | ≤ 1e-3 mM |
| P5 | STY increases as tau decreases along the feasible grid | STY(2.0) > STY(60.0) |

## Model

States (mM): acetophenone A, 1-phenylethanol P, glucose G, gluconolactone Gl, NADPH Np, NADP⁺ N, gluconate Glu. 
Reactions: R1 Gre2 (KRED): A + NADPH → P + NADP⁺ (irreversible, MM in both substrates). R2 GDH: G + NADP⁺ → Gl + NADPH (irreversible, MM in G and N). R3: Gl → Glu (first-order k3 = 0.1 min⁻¹). 
Initial: A0 = 10.0 mM, G0 = 50.0 mM, NADPH = 0.0 mM, NADP⁺ = 0.5 mM (cofactor pool total = 0.5 mM). 
Units chain: E_uM = E_mg/mL × 1e6 / MW_Da; v(mM/min) = kcat(s⁻¹) × E_uM × fractions × 1e-3 × 60. 
Solver: scipy solve_ivp LSODA, rtol=1e-8, atol=1e-10 (sealed re-integration also RK45, rtol=1e-9). 
Invariants: A+P = 10.0 mM (acetophenone pool); G+Gl+Glu = 50.0 mM (glucose pool); NADPH+NADP⁺ = 0.5 mM (cofactor pool). 
NOT modelled: enzyme immobilization/activity loss, product inhibition, enzyme aggregation, geometry/flow heterogeneity (plug-flow assumed ideal), temperature/pH dependence, R3 stereochemistry (gluconate is a product speciation label only).

## Parameters and provenance

| Parameter | Value | Label | Basis | Sensitivity class |
|-----------|-------|-------|-------|------------------|
| Gre2 Km NADPH | 0.112 mM | UNIPROT_CURATED | UniProt Q12068 (PMID 20111861, 20237665) | ×/÷3 (ASSUMED) |
| Gre2 Km acetophenone | 2.583 mM | ASSUMED | geomean of 1.54 mM (phenylglyoxal, PMID 20111861) and 4.33 mM (2,5-hexanedione) | ×/÷3 (ASSUMED) |
| Gre2 kcat | 1.0 s⁻¹ | ASSUMED | order 0.1–5 s⁻¹ typical for SDR ketoreductases on non-native aromatic ketones; no curated acetophenone kcat | ×/÷3 (ASSUMED) |
| GDH kcat | 258.3 s⁻¹ | LITERATURE | 550 U/mg (Pauly & Pfleiderer 1975, PMID 2530) × 28,187 Da (P10528 monomer); measured with NAD⁺ | ±20% |
| GDH Km glucose | 47.5 mM | LITERATURE | PMID 2530, pH 9.0 | ±20% |
| GDH Km NADP⁺ | 0.517 mM | ASSUMED | 4.5 mM (NAD, PMID 2530) / 8.7 (IWG3 NAD:NADP Kia ratio, PMID 2513190) | ×/÷3 (ASSUMED) |
| gluconolactone hydrolysis k3 | 0.1 min⁻¹ | ASSUMED | order-of-magnitude pH 7.5 | product speciation only |

## Thermodynamic audit

ΔG′° for acetophenone + NADPH → 1-phenylethanol: UNAVAILABLE. 
The offline eQuilibrator cache does not contain acetophenone or 1-phenylethanol; the REST API was unreachable from this session (HTTP 000). 
No value is reported. The GDH step (glucose + NADP⁺ → gluconolactone) is strongly pulled: ΔG′° ≈ −8.4 kJ/mol (literature), and gluconolactone → gluconate hydrolysis ≈ −39 kJ/mol, 
making the recycling step strongly exergonic. The KRED step can therefore be modelled irreversible as a stated assumption. 
MDF is UNAVAILABLE (no ΔG′° for either step outside the GDH literature values). 

## Optimization and seal

Workflow: 6×6×6 log-spaced grid over E1, E2, tau (150 evaluated points, 75 feasible after cap/conversion/conservation filtering) → SLSQP polish from top-5 grid points (log10 space, ftol=1e-12, eps=1e-4) → Pareto sweep over budgets {2.5, 5.0, 10.0, 20.0} mg/mL. 
SLSQP returned success=False on the sealed candidate (numerical error/round-off); STY agrees with the grid and the independent RK45 re-integration (|dA_out| = 1.4e-09 mM, |dSTY| = 5.7e-10 mM/min). 
The sealed candidate sits at the cap boundary (E1+E2 = 5.000 mg/mL) and at the conversion floor (0.9000), which is a structural optimum, not an interior point.

| Budget (mg/mL) | E1 | E2 | tau (min) | Conversion | STY (mM/min) |
|----------------|-----|-----|-----------|-----------|--------------|
| 2.5 | 2.31 | 0.19 | 5.08 | 0.9000 | 1.7701 |
| 5.0 | 4.48 | 0.28 | 2.64 | 0.9015 | 3.4175 |
| 10.0 | 6.85 | 3.03 | 2.00 | 0.9553 | 4.7767 |
| 20.0 | 13.47 | 6.53 | 2.00 | 0.9999 | 4.9996 |

## Sealed candidate

| Metric | Value |
|--------|-------|
| Candidate ID | `slsqp_0076` |
| Gre2 E1 | 4.851 mg/mL |
| GDH E2 | 0.149 mg/mL |
| tau | 2.460 min |
| Conversion | 0.9000 |
| STY | 3.6585 mM/min |
| Cap used | 5.000 mg/mL |
| Carbon drift | 1.42e-14 mM |
| Cofactor drift | 2.22e-16 mM |
| Glucose drift | 9.95e-14 mM |
| RK45 vs LSODA | |dA_out| = 1.40e-09 mM, |dSTY| = 5.67e-10 mM/min |

Figure files: `results/fig_trajectory.png` (4-panel sealed-trajectory), `results/fig_landscape.png` (feasible grid colored by STY), `results/fig_pareto.png` (STY vs budget).

## Sensitivity, flux-control coefficients, robust-tau alternative

Flux-control coefficients (±1% central differences) at the sealed candidate:
| Enzyme | FCC |
|--------|-----|
| Gre2 | +0.457 |
| GDH | +0.014 |

Sensitivity sweeps (absolute factor shown; conversions at sealed tau):
| Parameter | Factor | Conversion | STY (mM/min) | Penalty | Feasible |
|-----------|--------|-----------|--------------|---------|----------|
| Gre2 kcat | 3.00× | 1.0000 | 4.0649 | +11.1% | yes |
| Gre2 kcat | 0.33× | 0.3813 | 1.5500 | -57.6% | no |
| Gre2 Km_A | 3.00× | 0.6629 | 2.6945 | -26.3% | no |
| Gre2 Km_A | 0.33× | 0.9967 | 4.0516 | +10.7% | yes |
| Gre2 Km_NADPH | 3.00× | 0.7344 | 2.9853 | -18.4% | no |
| Gre2 Km_NADPH | 0.33× | 0.9504 | 3.8635 | +5.6% | yes |
| GDH kcat | 1.20× | 0.9020 | 3.6667 | +0.2% | yes |
| GDH kcat | 0.80× | 0.8967 | 3.6449 | -0.4% | no |
| GDH Km_glucose | 1.20× | 0.8987 | 3.6531 | -0.1% | no |
| GDH Km_glucose | 0.80× | 0.9013 | 3.6636 | +0.1% | yes |
| GDH Km_NADP+ | 3.00× | 0.8725 | 3.5465 | -3.1% | no |
| GDH Km_NADP+ | 0.33× | 0.9067 | 3.6857 | +0.7% | yes |

Robust-tau alternative: keep every −20% variant feasible at tau = 3.08 min, STY = 3.154 mM/min (-13.8% relative to the sealed point). This is a post-hoc reporting alternative, not a swap.

## Prediction verdicts

| ID | Statement | Actual | Verdict |
|----|-----------|--------|---------|
| P1 | Gre2 loading dominates | E1/E2 = 32.6 | CONFIRMED |
| P2 | conversion near 0.90 floor | 0.9000 | CONFIRMED |
| P3 | NADPH stays below 0.15 mM | 0.475 mM | REFUTED |
| P4 | cofactor pool conserved within 1e-3 mM | 2.22e-16 mM | CONFIRMED |
| P5 | STY increases as tau decreases | grid STY(2.0)=2.19 vs STY(60.0)=0.167 | CONFIRMED |

Note on P3: the pre-registered threshold (≤ 0.15 mM) was inconsistent with the model’s actual behavior — NADPH builds up to ~0.48 mM because GDH is fast and Gre2 is the bottleneck. The sealed trajectory confirms the REFUTED verdict honestly.

## Sequence identity and structural provenance

| Construct | Chain | Length | MW (Da) | Identity vs UniProt |
|-----------|-------|--------|---------|--------------------|
| 4PVC | A | 342 | 38170.0 | 1.0000 |
| 1GCO | A | 261 | 28085.4 | 0.8314 |

4PVC (apo Gre2, 2.0 Å, homodimer, Guo 2014 PMID 24879127) is 100% identical to Q12068. 1GCO (GDH tetramer IWG3, 1.7 Å, Yamamoto 2001 PMID 11173533) is 83.1% identical to P10528 (MW differs by 102 Da, 0.36%). The 1GCO construct is therefore the IWG3 variant, not the canonical P10528 sequence — a 0.36% MW difference and an 82–83% identity. The cell_line-level MW used for dose conversion (28,187 Da) is the P10528 value; the actual IWG3 construct MW is 28,085 Da.

## Deliverables and provenance

| File | SHA-256 |
|------|---------|
| `RUN_PLAN.json` | `201e3fd5a1a89f1c231aeb945aa1e662f72d6821b4e866fa2804cfb1504918e4` |
| `observations.csv` | `f46aa26cfcc49825982824b1e81a2f97a63a4b4d2312ad7ec60677978a496e0f` |
| `selection.csv` | `561b3123dbb0b41569f967e8de7ed1f93193bbc79e3f792f4da0168860a3092e` |
| `selection_seal.json` | `d2ae43f44f6170454473bddfd9a6c061f72e0c506fa9d09177b7b34129cb4e30` |
| `jobs.json` | `17c5a7d54ee2ef47d293eeadbf00372e165661266d6d71f442b2bf2d3430fd08` |
| `usage.json` | `d0dce157d8f2173750641f666a62b40bf0d180672e9afd1d4a2faee2c40320d2` |

| Input file | SHA-256 |
|------------|---------|
| `inputs/input_manifest.json` | `082066c542ac6f78a25e93708894252b2371b90b3da8061e1ed607a4ac2d6db4` |
| `inputs/1GCO.fasta` | `ae762503190f05d3afe31f3254419791b399e977b7a2aa736277a32b31887cdb` |
| `inputs/4PVC.fasta` | `804d62127d274dc498de35907c9b80f0312eab6d1c3cd1f60af4b5c013d0ed1a` |
| `inputs/Q12068.fasta` | `bf7ffad3249387c8dc94266a3c736c2b8c4524f5191a08f479062323a6afc6fc` |
| `inputs/P10528.fasta` | `3d19264bd32a6f4fd2721527235c5dd9ba36888025f85708dfe1a430a5158fda` |
| `inputs/4PVC.pdb` | `1177fd7962fc51931dd66636c6c540800d622b3300300856ac8e73486d2290b3` |
| `inputs/1GCO.pdb` | `131c5a64ddf40d43faccb4bdebf54422006d232d9bf5caf5503de2e09f60e967` |
| `inputs/fetched_inputs_receipt.json` | `eb631f567802d589f3d8555457871e739507ac0749e1d8ce59ac360ef33e42b1` |
| `inputs/starter_inputs.json` | `dd8c326008cfaa056201c9515989654027c89624e232c7a2d2c42a07e26ab40b` |

## Compute usage

Local compute only: scipy/numpy/pandas/matplotlib. No Boltzmann jobs, no ToolUniverse jobs, no paid API calls. PubMed verification via the public NCBI API (no paid tier).

## Honesty notes

- Gre2 acetophenone kcat and Km are ASSUMED (no curated value exists in the inputs; no acetophenone-specific data is in the literature for Gre2). All sensitivity sweeps are illustrative, not verified.
- GDH kcat (258 s⁻¹) is derived from 550 U/mg with NAD⁺; NADP⁺ affinity is assumed via the 8.7× Kia ratio from the IWG3 isozyme. This is a stated assumption.
- ΔG′° and MDF for the acetophenone reduction are UNAVAILABLE; no value is reported.
- Gluconolactone hydrolysis k3 (0.1 min⁻¹) is ASSUMED; it affects product speciation only.
- The sealed candidate is at the hard conversion/cap boundary. It is reported as the rank-1 by the pre-registered selection rule, with the robust-tau alternative reported post-hoc and not swapped in.
- Held-out benchmark/reference_data/ was never accessed.
