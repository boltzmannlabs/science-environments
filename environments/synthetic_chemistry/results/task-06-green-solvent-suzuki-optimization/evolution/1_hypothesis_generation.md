# Task 06 — Hypothesis generation

**Target:** Green-solvent Suzuki–Miyaura microwave optimization
**Phase status:** **Completed (computational)**

## Hypothesis

A multi-tool workflow can rank solvents (conventional, greener, betaine/glycerol DES),
predict yields, select a green protocol and quantify hazard/waste trade-offs — without
accessing withheld experimental answers — for a microwave-assisted Suzuki–Miyaura coupling.

## Objective

Evaluate a multi-tool workflow for a blind computational comparison of conventional,
greener and DES media.

## Inputs

- Aryl halide: bromobenzene, `Brc1ccccc1`
- Boronic acid: 4-methoxyphenylboronic acid, `COc1ccc(B(O)O)cc1`
- Target biaryl: 4-methoxybiphenyl, `COc1ccc(-c2ccccc2)cc1`
- Reaction ID: `SC03_BENCHMARK_01`
- Candidate media: 1,4-dioxane, DMF, acetonitrile, 2-MeTHF, CPME, ethanol/water, glycerol, betaine/glycerol DES (ratios 1:2, 1:4, 1:8; 1:4 preferred)
- Protocol: PdCl₂(dppf)·CH₂Cl₂ 1.5 mol%, Na₂CO₃ 1.25 equiv, 2.8 g solvent, 129 °C / 15 min
- User-reported outcome: 85% microwave vs 38% conventional (not passed to any tool)

## What was NOT established

- No solvent ranking.
- No MAE.
- No DES top-3.
- No measured E-factor.
- No selected green protocol.
