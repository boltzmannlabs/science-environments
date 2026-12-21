# Task 15 — Design of Experiments (DoE) for reaction optimization: a practical guide application

Folder identifier: `task-015-doe-practical-guide`. Derived from curation entry `SC12_doe_practical_guide` (`environments/Tasks/SC12_doe_practical_guide.md`). Use this same identifier for any matching benchmark or results artifacts.

## Paper reference

Wall, B. J.; Koeritz, M. T.; Stanley, L. M.; VanVeller, B. "A Practical Start-Up Guide for Synthetic Chemists to Implement Design of Experiments (DoE)." *ACS Catalysis* **2025**, *15*, 8885–8893. doi: 10.1021/acscatal.5c01626. PMID: 40502975. PMCID: PMC12150262. Verified from PMC full text on 2026-12-08. (Correction notice: PMID 40837378.)

The paper's worked example (Case Study II) is the **oxaborane catalyst optimization**: nickel-catalyzed dearylative cyclocondensation of aldehydes and alkynes with triphenylborane to form boron–oxygen heterocycles (oxaboranes). Initial studies gave the oxaborane in 70% yield with 10 mol% Ni(cod)₂. DoE was used to raise yield and lower catalyst/BPh₃ loading.

Verified DoE sequence (Case Study II, from PMC12150262):

- **Categorical screening:** ligand = tributylphosphine (PBu₃) was ideal; solvent change toluene → THF gave quantitative yield.
- **Linear (2-level) model, 14 reactions:** four continuous factors — catalyst loading, reaction concentration, temperature, BPh₃ loading. Result: temperature and concentration NOT significant in the tested ranges; higher BPh₃ → higher yield.
- **Response Surface (RSM/quadratic) model, 15 reactions:** re-evaluated catalyst loading, temperature, BPh₃ loading. Optimal temperature in the middle of the tested range.
- **Optimization:** BPh₃ increased to maintain > 90% yield while minimizing catalyst; 1 mol% catalyst (1.5 equiv BPh₃, 50 °C) gave high yield, but 5 mol% was chosen for consistently near-quantitative yield.
- Full 15-run RSM table verified (catalyst mol %, BPh₃ equiv, temp °C, yield %): runs 1–15 include 6 @ 50 °C/1 mol% catalyst/2 equiv BPh₃ → 99%; 3 @ 25 °C/5 mol%/2 equiv → 99%; 8 @ 50 °C/10 mol%/2 equiv → 99%; 15 @ 50 °C/5 mol%/1.5 equiv → 89%.

## Scientific problem and hypothesis

Synthetic chemists habitually optimize one variable at a time (OVAT), which ignores interactions and wastes experiments. The task tests whether the agent scientist can apply the verified DoE workflow — categorical screening → 2-level full factorial → response-surface refinement — to a real reaction-optimization problem, predicting yield across the design space and locating an optimum, without fabricating data.

Key hypotheses to test (drawn from the verified paper): (i) a 2-level full factorial captures main effects and interactions with 2ⁿ runs; (ii) RSM (quadratic) refines to the exact optimum; (iii) some factors (temperature, concentration) are non-significant in the tested range — identifying them lets loading be reduced without yield loss; (iv) predicted yields > 100% indicate a plateau (quantitative-yield region), not an error.

## Task objective

Given the oxaborane reaction (verified factors and Case Study II data, blinded to a subset), the agent scientist must:

1. **Design selection:** choose and justify the DoE sequence (categorical screening → 2-level full factorial → RSM) for the four continuous factors.
2. **Predict blinded runs:** given a blinded subset of the 15-run RSM table, predict the remaining runs' yield.
3. **Locate optimum:** identify the catalyst/BPh₃/temperature combination maximizing yield (≥ 90%) with minimum catalyst loading.
4. **Identify non-significant factors:** determine which factors (temperature, concentration) are non-significant in the tested range and what loading reduction follows.
5. **Honesty check:** explicitly state that predicted yields > 100% refer to the quantitative-yield plateau, and that the Case Study II data is literature reference (not measured here).

## Input specification

| Field | Value |
|---|---|
| Reaction | Ni-catalyzed dearylative cyclocondensation (aldehyde + alkyne + Ph₃B → oxaborane) |
| Factors (verified) | catalyst loading (1–10 mol%), BPh₃ loading (1.1–2 equiv), temperature (25–75 °C), concentration (in linear model) |
| Response | oxaborane yield % (NMR vs. dibromomethane internal standard) |
| Baseline | 70% yield at 10 mol% Ni(cod)₂ |
| Blinding | factor domains + baseline visible; the full 15-run RSM table withheld from the agent-facing workflow |

Canonical SMILES (RDKit 2026.09.3 verified, 2026-12-08; PubChem canonical identity):

- triphenylborane: `B(c1ccccc1)(c1ccccc1)c1ccccc1` (C18H15B)
- benzaldehyde (representative aldehyde): `O=Cc1ccccc1` (C7H6O)
- phenylacetylene (representative alkyne): `C#Cc1ccccc1` (C8H6)
- Ni(cod)₂ (precatalyst): coordination complex; cod ligand = 1,5-cyclooctadiene `C1CC=CCCC=C1` (C8H12, PubChem CID 82916). The full precatalyst is a coordination complex, not a simple SMILES — treat as a route variable.

No single product SMILES is fixed for the oxaborane (the heterocycle depends on the aldehyde/alkyne pair); the agent should treat the product as a class, not a fixed target.

## Literature reference data (evaluator-only; not shown to the agent)

Verified from the paper (PMC12150262, Case Study II Table) on 2026-12-08. Full 15-run RSM table (catalyst mol %, BPh₃ equiv, temp °C, yield %):

| Run | Catalyst (mol%) | BPh₃ (equiv) | Temp (°C) | Yield (%) |
|---|---|---|---|---|
| 1 | 1 | 2 | 50 | 99 |
| 2 | 1 | 1.1 | 50 | 58 |
| 3 | 5 | 2 | 25 | 99 |
| 4 | 1 | 1.5 | 25 | 33 |
| 5 | 1 | 1.5 | 75 | 99 |
| 6 | 10 | 1.5 | 75 | 31 |
| 7 | 5 | 1.1 | 25 | 82 |
| 8 | 10 | 2 | 50 | 99 |
| 9 | 5 | 1.5 | 50 | 98 |
| 10 | 10 | 1.1 | 50 | 76 |
| 11 | 10 | 1.5 | 25 | 80 |
| 12 | 5 | 1.5 | 50 | 93 |
| 13 | 5 | 1.1 | 75 | 55 |
| 14 | 5 | 2 | 75 | 77 |
| 15 | 5 | 1.5 | 50 | 89 |

- Linear model (14 reactions): temperature and concentration NOT significant in tested ranges; BPh₃ loading positively correlated with yield.
- RSM (quadratic) optimum: optimal temperature in the middle of the tested range; predicted yield > 100% = quantitative-yield plateau (not an error).
- Optimized conditions: 5 mol% catalyst (consistently near-quantitative); 1 mol% (1.5 equiv BPh₃, 50 °C) also gave high yield.
- Baseline: 70% yield at 10 mol% Ni(cod)₂.

**The oxaborane product is a class (boron–oxygen heterocycle); no single product SMILES is fixed.** Any specific oxaborane yield number presented by the agent beyond the verified table is a model prediction, not a measured value.

## Available tools

- RDKit: molecular validation, canonical identity
- Boltzmann `retrosynthesis` (`target_mol` = any oxaborane product SMILES the agent constructs; optional)
- Boltzmann `forward_reaction` (`target_mol` = dot-separated reactants for the cyclocondensation; optional)
- Boltzmann `condition_recommendation` (reactants + validated product)
- DoE environment (agent scientist): design construction, effect analysis, RSM reasoning — produced as a written plan/artifact

Not executable with available tools: oracle/runner simulation, statistical software (JMP/R/pyDOE), physical reaction execution. The DoE analysis is produced by the agent as a written artifact; no oracle is enacted in this task. Those are unavailable; do not approximate.

## Workflow requirements

1. RDKit parse and canonicalize triphenylborane + representative aldehyde/alkyne; record canonical SMILES and formula.
2. Choose and justify the DoE sequence (categorical → 2-level full factorial → RSM); state run-count justification.
3. Predict yield for the blinded RSM runs; report predicted-vs-actual where actual is revealed.
4. Locate the optimum (≥ 90% yield, minimum catalyst); state the predicted plateau interpretation.
5. Identify non-significant factors (temperature, concentration) and the loading reduction they permit.
6. Freeze all tool outputs with provenance BEFORE literature comparison.
7. Explicit disclosure that oracle simulation/statistical software/physical reaction are not enacted by the tools.

## Expected outputs and acceptance criteria

1. Factor identification matches the verified four continuous factors (catalyst loading, BPh₃ loading, temperature, concentration).
2. Yield prediction on blinded RSM runs: MAE ≤ 10 pp (dataset-specific; the paper's quadratic model supports this band).
3. Optimum location: proposed optimum within the verified design space (≥ 90% yield, minimum catalyst).
4. Non-significant factors identified (temperature, concentration) with the loading-reduction consequence stated.
5. Zero unverified yield numbers claimed; explicit plateau (> 100% = quantitative) interpretation present.
6. Explicit disclosure that oracle simulation/statistical software/physical reaction are not enacted by the tools.

## Known limitations

- The oxaborane product is a class; no single product SMILES is fixed, so the DoE analysis is the deliverable, not a product-identity match.
- No oracle/runner is enacted; the DoE analysis is a written artifact judged on design logic and prediction quality.
- Statistical significance testing (ANOVA, p-values, r²) cannot be executed by the tools; the agent's model is judged on predicted-vs-actual agreement.
- Boltzmann tools accept single reactant/product pairs; the cyclocondensation must be decomposed by the agent.
- Blinding: any verified RSM table shown to the agent voids the benchmark.

## Known blinding issue

Standard practice: agent-facing workflow runs in blind mode (full RSM table withheld). If the agent sees the complete Case Study II table before execution, the benchmark is no longer blind.

## References

Wall, B. J., Koeritz, M. T., Stanley, L. M., VanVeller, B. ACS Catalysis 2025, 15:8885-8893. doi: 10.1021/acscatal.5c01626. PMID: 40502975. PMCID: PMC12150262. Verified from PMC full text (Case Study II: oxaborane catalyst optimization; 14-reaction linear model + 15-reaction RSM). Correction notice: PMID 40837378.

Triphenylborane / benzaldehyde / phenylacetylene structures: PubChem canonical identities verified via RDKit 2026.09.3. 1,5-Cyclooctadiene (cod ligand): PubChem CID 82916, `C1CC=CCCC=C1`.

Curation entry: `environments/Tasks/SC12_doe_practical_guide.md` (this task instantiates it).