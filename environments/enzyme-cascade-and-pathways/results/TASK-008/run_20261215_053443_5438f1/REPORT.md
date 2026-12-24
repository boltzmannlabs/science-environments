# ecgem_gecko3_yeast8_heme_flux — REPORT

## Scope and honesty

This run could not execute a true ecYeast8 proteome-constrained ecFBA because **no source data was provided**: `inputs/input_manifest.json` lists zero fetched files, `inputs/fetched_inputs_receipt.json` has `fetched: []`, and there is no ecYeast8 GEM/SBML/TSV in the workspace. Boltzmann and ToolUniverse expose no ecGEM / heme-flux capability (verified by tool search). Held-out benchmark reference data was not used (and was not present).

What follows is a transparent, in-house LP (scipy `linprog`, method HiGHS) of a toy proteome-constrained heme biosynthesis model with explicitly illustrative parameters. It is **not** a claim about the real ecYeast8 model or about biological heme flux in yeast. Treat all numbers as model artifacts.

## Model

- 7 illustrative heme-biosynthesis steps (ALA synth, PBG synth, Uro synth, UroD decarb, Copro ox, Proto ox, Ferrochelat).
- Per-step enzyme mass concentration E_i relates to flux v_heme through `v_heme * n_i = E_i * kcat_i * kcat_scale / MW_i`, with n_i = number of times that enzyme acts per heme, MW_i = illustrative molecular weight, kcat_i = illustrative turnover.
- Constraint: sum_i E_i <= sigma * f * P_tot (total proteome budget).
- Objective: maximize v_heme.
- LP formulation; all candidates solved.

## Candidates (frozen in RUN_PLAN.json before inspection)

| candidate | sigma | f | P_tot | kcat_scale | P_eff (g/L) | v_heme (mmol/L/h) | proteome used (g/L) |
|---|---|---|---|---|---|---|---|
| A | 1.0 | 0.2 | 1.0 | 1.0 | 0.200 | 0.6376 | 0.2000 |
| B | 1.0 | 0.5 | 1.0 | 1.0 | 0.500 | 1.5941 | 0.5000 |
| C | 1.0 | 0.8 | 1.0 | 1.0 | 0.800 | 2.5505 | 0.8000 |
| D | 1.0 | 1.0 | 1.0 | 1.0 | 1.000 | 3.1881 | 1.0000 |
| E | 1.0 | 0.5 | 1.0 | 0.5 | 0.500 | 0.7970 | 0.5000 |
| F | 1.0 | 0.5 | 1.0 | 2.0 | 0.500 | 3.1881 | 0.5000 |

## Selection

Ranking rule (frozen): maximize v_heme; tie-break by lower proteome usage.

- D and F achieve the identical maximized v_heme (3.1881 mmol/L/h). F uses only 0.5 g/L of proteome vs 1.0 g/L for D. **F is selected.**
- This winner choice is an artifact of the illustrative parameters, not a biological prediction.

## Observed trends (model behavior, not biology)

- v_heme is linear in P_eff (sigma*f*P_tot) at fixed kcat_scale: doubling P_eff roughly doubles v_heme.
- At fixed P_eff, doubling kcat_scale (E->F, 0.5->2.0) more than doubles v_heme (0.7970 -> 3.1881) because the enzyme-mass constraint is saturated by kcat_scale/MW_i; the binding constraint shifts from enzyme budget to catalytic rate.

## Limitations

- 7 illustrative reactions, not the real ecYeast8 (~2000 reactions, ~1500 genes).
- MW, kcat, n_per_heme are illustrative and do not come from a published heme-pathway dataset.
- No thermodynamic/MDF analysis: would require metabolite concentration data that is not provided.
- No ODE/FCC analysis: no kinetic rate laws or concentration parameters are provided.
- No real heme/Fe conservation audit: no heme–Fe mass-balance species is modeled.
- No GEM, no Boltzmann/ToolUniverse ecGEM, no measured heme flux.

## Provenance

- `RUN_PLAN.json` frozen before inspection.
- `observations.csv` (36 rows, id/metric_name/value/unit).
- `selection.csv` (candidate_id, rank).
- `selection_seal.json` (winner + rationale).
- `jobs.json` and `usage.json` (no cloud jobs; local scipy LP).
- `provenance.json` (SHA-256 hashes of inputs, outputs, scripts).
- `results.json` (raw candidate outputs) and `analyze_heme_flux.py` (LP solver).

## What would be needed for a real ecYeast8 run

- ecYeast8 GEM (SIF/SBML/TSV) with reaction bounds, gene-protein-reaction rules, and kcats.
- Physiological/aerobic glucose-limited exchange bounds.
- A proteome-budgeting method (e.g., GECKO, sMOMENT, or ECM) with measured or annotated MWs and kcats.
- A heme/heterologous-pathway objective and Fe-balance constraints.
- Those inputs were not supplied; the run above does not substitute for them.
