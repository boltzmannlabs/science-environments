# REPORT.md — thermo_equilibrator3_mdf_central_carbon

**Task ID:** `thermo_equilibrator3_mdf_central_carbon`
**Environment:** `enzyme-cascade-and-pathways`
**Date:** 2026-12-15
**Method:** equilibrator-api (Python) + bundled mini compound cache (offline)
**Conditions:** pH 7.5, ionic strength 0.25 M, pMg 3.0, T = 298.15 K

## 1. Objective
Compute thermodynamic quantities (standard transformed Gibbs energies, ΔG°′, full covariance matrix, physiological ΔG, Max-min Driving Force [MDF]) for three central-carbon pathways: EMP glycolysis, Entner–Doudoroff (ED) pathway, oxidative pentose phosphate pathway (PPP).

## 2. Per-reaction ΔG′° (standard state, 1 M) and physiological ΔG

### EMP
| # | Reaction | ΔG°′ (kJ/mol) | Phys dG (kJ/mol) |
|---|---|---|---|
| 0 | `glc__D + atp = g6p + adp` | -20.40 ± 0.43 | -34.09 |
| 1 | `g6p = f6p` | +2.64 ± 0.38 | +2.64 |
| 2 | `f6p + atp = fdp_B + adp` | -16.69 ± 2.25 | -32.10 |
| 3 | `fdp_B = g3p + dhap` | +22.05 ± 2.30 | +10.63 |
| 4 | `g3p = dhap` | -5.62 ± 0.55 | -5.62 |
| 5 | `g3p + nad + pi = 13dpg + nadh` | +1.16 ± 0.41 | -1.11 |
| 6 | `M_13dpg + adp = M_3pg + atp` | -19.55 ± 0.44 | -4.14 |
| 7 | `M_3pg = M_2pg` | +4.47 ± 0.36 | +4.47 |
| 8 | `2pg = pep + h2o` | -3.81 ± 0.30 | -3.81 |
| 9 | `pep + adp = pyr + atp` | -25.03 ± 0.42 | -15.33 |

### ED
| # | Reaction | ΔG°′ (kJ/mol) | Phys dG (kJ/mol) |
|---|---|---|---|
| 0 | `g6p + nadp + h2o = 6pgc + nadph` | -32.20 ± 1.04 | -41.90 |
| 1 | `6pgc = 2ddg6p + h2o` | -42.84 ± 2.57 | -42.84 |
| 2 | `2ddg6p = g3p + pyr` | +16.26 ± 2.07 | +4.85 |
| 3 | `g3p = dhap` | -5.62 ± 0.55 | -5.62 |
| 4 | `g3p + nad + pi = 13dpg + nadh` | +1.16 ± 0.41 | -1.11 |
| 5 | `M_13dpg + adp = M_3pg + atp` | -19.55 ± 0.44 | -4.14 |
| 6 | `M_3pg = M_2pg` | +4.47 ± 0.36 | +4.47 |
| 7 | `2pg = pep + h2o` | -3.81 ± 0.30 | -3.81 |
| 8 | `pep + adp = pyr + atp` | -25.03 ± 0.42 | -15.33 |

### PPP
| # | Reaction | ΔG°′ (kJ/mol) | Phys dG (kJ/mol) |
|---|---|---|---|
| 0 | `g6p + nadp + h2o = 6pgc + nadph` | -32.20 ± 1.04 | -41.90 |
| 1 | `6pgc + nadp = ru5p__D + co2 + nadph` | +10.31 ± 3.18 | -5.09 |
| 2 | `ru5p__D = xu5p__D` | -3.39 ± 1.15 | -3.39 |
| 3 | `e4p + xu5p__D = g3p + f6p` | -10.30 ± 1.92 | -4.59 |
| 4 | `s7p + g3p = e4p + f6p` | -0.94 ± 1.41 | -0.94 |

## 3. Max-min Driving Force (Noor et al. 2014 convention: MDF = min of −ΔG = −max ΔG)

| Pathway | Standard MDF | Physic MDF | Std bottleneck | Phys bottleneck |
|---|---|---|---|---|
| EMP | -22.05 kJ/mol | -10.63 kJ/mol | `fdp_B = g3p + dhap` | `fdp_B = g3p + dhap` |
| ED | -16.26 kJ/mol | -4.85 kJ/mol | `2ddg6p = g3p + pyr` | `2ddg6p = g3p + pyr` |
| PPP | -10.31 kJ/mol | 0.94 kJ/mol | `6pgc + nadp = ru5p__D + co2 + nadph` | `s7p + g3p = e4p + f6p` |

**Note (min dG convention, for transparency):**
- EMP: std min dG = -25.03 kJ/mol, phys min dG = -34.09 kJ/mol
- ED: std min dG = -42.84 kJ/mol, phys min dG = -42.84 kJ/mol
- PPP: std min dG = -32.20 kJ/mol, phys min dG = -41.90 kJ/mol

## 4. Mg²⁺ (pMg) sensitivity

| pMg | EMP std MDF | EMP phys MDF | ED std MDF | ED phys MDF | PPP std MDF | PPP phys MDF |
|---|---|---|---|---|---|---|
| 2.0 | -21.61 | -10.20 | -15.94 | -4.52 | -10.16 | +2.83 |
| 2.5 | -21.94 | -10.52 | -16.16 | -4.75 | -10.19 | +1.54 |
| 3.0 | -22.05 | -10.63 | -16.26 | -4.85 | -10.31 | +0.94 |
| 3.5 | -22.08 | -10.67 | -16.30 | -4.89 | -10.38 | +0.71 |

## 5. Covariance matrix (standard state, ΔG°′ units kJ²/mol²)

Full covariance matrices are reported in `observations.csv` and are shown below.

### EMP (10×10)
```
  +0.187  -0.020  -0.012  +0.003  +0.008  -0.001  -0.004  -0.006  -0.004  -0.001
  -0.020  +0.146  -0.063  +0.035  +0.011  -0.001  -0.003  -0.003  -0.002  -0.003
  -0.012  -0.063  +5.080  -4.873  -0.057  +0.012  -0.010  -0.003  -0.005  -0.005
  +0.003  +0.035  -4.873  +5.287  -0.129  -0.027  -0.009  -0.024  -0.012  -0.020
  +0.008  +0.011  -0.057  -0.129  +0.301  +0.009  +0.010  +0.013  +0.008  +0.018
  -0.001  -0.001  +0.012  -0.027  +0.009  +0.165  -0.121  -0.002  -0.001  -0.002
  -0.004  -0.003  -0.010  -0.009  +0.010  -0.121  +0.195  -0.004  -0.002  -0.005
  -0.006  -0.003  -0.003  -0.024  +0.013  -0.002  -0.004  +0.130  -0.006  -0.013
  -0.004  -0.002  -0.005  -0.012  +0.008  -0.001  -0.002  -0.006  +0.093  -0.010
  -0.001  -0.003  -0.005  -0.020  +0.018  -0.002  -0.005  -0.013  -0.010  +0.179
```

### ED (9×9)
```
  +1.080  -0.921  -0.000  -0.031  +0.004  +0.002  -0.005  -0.005  -0.005
  -0.921  +6.605  -4.298  -0.360  +0.005  +0.023  +0.058  +0.045  +0.115
  -0.000  -4.298  +4.298  +0.000  -0.000  +0.000  -0.000  +0.000  +0.000
  -0.031  -0.360  +0.000  +0.301  +0.009  +0.010  +0.013  +0.008  +0.018
  +0.004  +0.005  -0.000  +0.009  +0.165  -0.121  -0.002  -0.001  -0.002
  +0.002  +0.023  +0.000  +0.010  -0.121  +0.195  -0.004  -0.002  -0.005
  -0.005  +0.058  -0.000  +0.013  -0.002  -0.004  +0.130  -0.006  -0.013
  -0.005  +0.045  +0.000  +0.008  -0.001  -0.002  -0.006  +0.093  -0.010
  -0.005  +0.115  +0.000  +0.018  -0.002  -0.005  -0.013  -0.010  +0.179
```

### PPP (5×5)
```
  +1.080  -0.456  -0.136  -0.170  -0.085
  -0.456  +10.089  -0.165  -0.206  -0.103
  -0.136  -0.165  +1.331  -0.485  -0.243
  -0.170  -0.206  -0.485  +3.692  -0.303
  -0.085  -0.103  -0.243  -0.303  +1.997
```

## 6. Selection
Primary metric: **physiological MDF (Noor et al. 2014)**, max over pathways.

| Rank | Pathway | Physiological MDF | Standard MDF |
|---|---|---|---|
| 1 | PPP | +0.94 kJ/mol | -10.31 kJ/mol |
| 2 | ED | -4.85 kJ/mol | -16.26 kJ/mol |
| 3 | EMP | -10.63 kJ/mol | -22.05 kJ/mol |

**Winner (physiological MDF):** PPP
**Winner (standard MDF):** PPP

## 7. Caveats & honest gaps
1. **Mini compound cache used (~62 MB)**; full 1.34 GB cache not downloaded. All 24 stored reactions are balanced (verified). EEG step list is from EMP/ED/PPP stoichiometries (see code in analysis/).
2. **Web API unreachable:** curl fails with DNS resolution error. Walked around by using the bundled mini compound cache.
3. **ED pathway simplified:** `2ddg6p = g3p + pyr` is the KDPG aldolase reaction aggregated into a single step. Real KDPG aldolase cleaves KDPG into glyceraldehyde-3-phosphate + pyruvate (equilibrator mini cache lacks explicit kdpg-2-PG species needed to represent split properly); physiological ΔG is computed under this assignment.
4. **Physiological abundances are illustrative** (literature-style WT values), not species-specific measurements. Physiological ΔG depends on these abundances.
5. **Uncertainty propagation to pathway-level MDF** is not performed; full covariance matrices are stored (see `observations.csv`) but MDF selection is based on the mean values only.
6. **pMg sensitivity** computed by re-running the full calculation at pMg ∈ {2.0, 2.5, 3.0, 3.5}.
7. **No Boltzmann/ToolUniverse jobs were submitted** — this task is a pure thermodynamic computation and the equilibrator-api Python package suffices.

## 8. Provenance
See `provenance.json` for SHA-256 hashes of all deliverables.

## 9. Deliverables
- `RUN_PLAN.json` — protocol, selection rules, gates
- `observations.csv` — per-reaction ΔG°′, standard errors, physiological ΔG, MDF, bottleneck per pathway
- `selection.csv` — pathway ranking by physiological MDF
- `selection_seal.json` — sealed winner
- `jobs.json` — completed jobs
- `usage.json` — usage accounting
- `REPORT.md` — this file
- `provenance.json` — SHA-256 hashes and environment metadata
