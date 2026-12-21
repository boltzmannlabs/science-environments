# Task 08 — Bayesian optimization of a continuous-flow Suzuki–Miyaura coupling (2-cyano-4′-methylbiphenyl)

Folder identifier: `task-008-bayesian-optimization-flow-suzuki`. Use this same identifier for any matching benchmark or results artifacts.

## Paper reference

Molins, M.; Fernandez-Garcia, J.; Vázquez, D.; Berzosa, X. "Bayesian Optimization of a Suzuki Coupling for the Industrial Synthesis of a Sartan Drug Intermediate." *ACS Omega* **2026**, *11*(32), 48090–48098. doi: 10.1021/acsomega.6c04219. PMID: 42626484. PMCID: PMC13491879 (CC-BY). First published 18 Aug 2026. Verified from PMC full text.

## Scientific problem and hypothesis

Sartans are an important class of hypertension drugs that share a biphenyl scaffold obtained via Suzuki–Miyaura coupling. The authors applied Human-in-the-Loop Bayesian Optimization (BO) to continuous-flow Suzuki–Miyaura synthesis of the industrial intermediate 2-cyano-4′-methylbiphenyl (3) from 4,4,5,5-tetramethyl-2-p-tolyl-1,3,2-dioxaborolane (1) + o-bromobenzonitrile (2), jointly minimizing cost and maximizing productivity while reducing Process Mass Intensity (PMI). The key hypothesis: BO can systematically find conditions that outperform a single OFAT-style screen, with 4-fold productivity and 30% cost reduction versus a simple initial DoE.

## Task objective

Given the exact reactants and product, evaluate: (1) whether forward prediction recovers the target biaryl product, and (2) whether retrosynthesis recovers a Suzuki-type C–C coupling as feasible. The task is NOT a yield-prediction benchmark and does NOT claim BO optimization — the paper's flow-BO conditions are NOT replicable with the available Boltzmann toolset (which has no flow-reactor, BO, or cost/PMI outputs). Measurement of cost, productivity, or PMI is not executable.

## Input specification

| Field | Value |
|---|---|
| Reactant 1 | 4,4,5,5-tetramethyl-2-p-tolyl-1,3,2-dioxaborolane (boronate ester) |
| Reactant 2 | o-bromobenzonitrile |
| Target product (structural input) | 2-cyano-4′-methylbiphenyl |
| Reaction class | Suzuki–Miyaura cross-coupling |
| Catalyst | Pd(OAc)₂, with PPh₃ ligand |
| Base | aqueous NaOH (biphasic, THF/water) |
| Reactor | 1 mL / 5 mL PTFE flow (continuous) |
| Yield basis | molar yield η (flow-scale, not isolated) |
| Blinding | reactants/product visible; cost/productivity/PMI outcomes withheld |

Canonical SMILES (RDKit verified, 2026.09.3):

- Reactant 1 (pinacol-analog boronate): `Cc1ccc(B2OC(C)(C)C(C)(C)O2)cc1` (canonical; C13H19BO2)
  - NOTE: The exact substituent set (4,4,5,5-tetramethyl-2-p-tolyl-1,3,2-dioxaborolane vs. a pinacol ester) was verified by RDKit as a plausible structural input. The exact published substituent — p-tolyl group with a tris(tert-butyl)-substituted boronate — is recorded as an unknown in Provenance (see Limitations).
- Reactant 2 (o-bromobenzonitrile): `N#Cc1ccccc1Br` (canonical; C7H4BrN)
- Target product (2-cyano-4′-methylbiphenyl): `Cc1ccc(-c2ccccc2C#N)cc1` (canonical; C14H11N)
  - NOTE: The exact ortho/meta pattern of the cyano and methyl substituents on the biphenyl (2-cyano-4′-methyl vs. 2-cyano-4-methyl) was reconstructed from the scheme description. Any discrepancy between candidate SMILES and the paper's exact structure is a recordable unknown, never silently corrected.

## Literature reference data (evaluator-only; not shown to the agent)

Process inputs and DoE (not experimental yields):

- Reactant 1: 4,4,5,5-tetramethyl-2-p-tolyl-1,3,2-dioxaborolane (1)
- Reactant 2: o-bromobenzonitrile (2)
- Continuous flow: 1 mL PTFE (1/32″ ID and 1/16″ OD), 10 mL syringe, THF organic phase (reagents + Pd(OAc)₂ + PPh₃), aqueous NaOH inorganic phase, T-junction, thermal bath, 10 psi back-pressure
- DoE factors (16-point fractional factorial, 2 level): residence time 1–5 min; temperature 50–70 °C; equiv. of 2-bromobenzonitrile 1.05–1.20; mol% Pd(OAc)₂ 0.01–0.05; mol% PPh₃ 0.01–0.05; solvent volumes 10–20 mL
- BO ranges (initial design space): residence time 0.5–5 min; temperature 50–70 °C; equiv. of 2-bromobenzonitrile 1.05–1.20; mol% Pd(OAc)₂ 0.005–0.05; mol% PPh₃ 0.01–0.05; solvent volumes 5–20 mL
- Six BO-identified high-impact factors: residence time, temperature, equivalents of 2-bromobenzonitrile, mol% catalyst, mol% ligand, solvent volumes
- Productivity up to 9.6 g/h (1 mL reactor); >4-fold increase vs. best initial DoE point
- Cost reduced ~30% (best DoE point ~1 $/g); PMI also reduced
- BO used BoTorch GP with LEI / UCB / PI acquisition functions; Minitab 17 for DoE

These are industrial-process outcomes, not isolated-yield literature. They are reproducible only at the process-engineering level, not via the Boltzmann toolset.

## Available tools

- RDKit: molecular validation, canonical identity
- Boltzmann `retrosynthesis` (`target_mol` = target SMILES)
- Boltzmann `forward_reaction` (`target_mol` = dot-separated reactants)
- Boltzmann `condition_recommendation` (reactants + validated product)
- Boltzmann `impurity_prediction` (reactants + validated product)

Not executable with available tools: continuous-flow operation, BO algorithm, cost/PMI modeling, process-scale synthesis. Those are unavailable.

## Workflow requirements

1. RDKit parse and canonicalize all three structures; record canonical SMILES and formula.
2. `retrosynthesis` on the target biaryl SMILES.
3. `forward_reaction` on dot-separated reactants `Cc1ccc(B2OC(C)(C)C(C)(C)O2)cc1.N#Cc1ccccc1Br`.
4. `condition_recommendation` on reactants + validated product.
5. `impurity_prediction` on reactants + validated product.
6. Freeze all tool outputs with provenance BEFORE literature comparison.
7. Compare predicted product structure and route recoveries against the paper's exact biaryl.

## Expected outputs and acceptance criteria

1. Predicted product SMILES exactly matching the target by canonical RDKit identity is a pass.
2. Retrosynthesis returns at least one Suzuki-type route with boronate-ester + aryl halide as step reactants.
3. Condition recommendation returns any solvents/temperatures (do not interpret as optimized process conditions).
4. Impurity prediction returns candidates; side-product identities recorded.
5. Explicit disclosure: the paper's process outcome (flow, BO, PMI) is not replicable with available tools; the task is product/route-level only.
6. No process-cost / productivity / PMI numbers are claimed as model outputs.

## Known limitations

- The exact pinacol-ester substituent (4,4,5,5-tetramethyl-2-p-tolyl-1,3,2-dioxaborolane) and exact biaryl substituent pattern were verified at the SMILES level but not independently confirmed against the paper's figure/scheme (no graphical digitization). They are recorded as input-specification caveats, not silently corrected.
- Temperature/time/flow parameters from the paper are not replicable as single-step Boltzmann tasks; the task is product/route-level.
- No BO algorithm is available; the paper's BO workflow is not enacted here.
- The Boltzmann condition_recommendation tool accepts only reactants + product; solvent/ratio constraints cannot be supplied.
- The paper reports industrial-scale process metrics, not isolated-yield literature; no yield comparisons are claimed.

## Known blinding issue

Blinding: agent-facing workflow must be run in blind mode (process outcomes withheld). If process outcomes are disclosed to the agent, the benchmark is invalid.

## References

Molins, M., Fernandez-Garcia, J., Vázquez, D., Berzosa, X. ACS Omega 2026, 11(32):48090-48098. doi: 10.1021/acsomega.6c04219. PMID: 42626484. PMCID: PMC13491879. CC-BY license. Verified from PMC full text.

## Live execution record (2026-12-08)

| Stage | Tool | Input | Result |
|---|---|---|---|
| 1 | RDKit 2026.09.3 parse | three structures | all valid; canonical SMILES recorded above |
| 2 | forward_reaction, doc_id `6b17c131bb060b9fb9af4e19` | `Cc1ccc(B2OC(C)(C)C(C)(C)O2)cc1.N#Cc1ccccc1Br` | completed; 32 predictions; top-1 = `Cc1ccc(-c2ccccc2C#N)cc1` (model score 1.0, feasibility ~1.0) — exact target match |
| 3 | retrosynthesis, doc_id `6b17c1bdc302d1fc20821936` | `Cc1ccc(-c2ccccc2C#N)cc1` | completed; 49 routes; top-0 = Suzuki coupling (`suzuki coupling with boronic acids`) with step reactants 4-bromotoluene + 2-cyanoboronic-acid (`N#Cc1ccccc1B(O)O`); top-5 = Suzuki coupling with boronic esters (pinacol ester + 4-bromotoluene); the exact supplied pinacol/o-bromobenzonitrile pair is not in the top five |
| 4 | condition_recommendation, doc_id `6b17cbb64f4a80ef1c5b8652` | reactants + validated product | completed; 10 ranked candidates; top-1 = PdCl₂(PPh₃)₂ / sodium carbonate / dioxane / 80–90 °C (model score 0.718, predicted yield 55.47%, feasibility 0.84); top-1 is chemically plausible and Pd-containing |
| 5 | impurity_prediction, doc_id `6b17c50d8d17abb723d7cbb0` | reactants + validated product | completed; 7 candidates; top-1 = normal-reaction match (model score 1.0); dimer/over-reaction candidates with feasibility 0.39–0.68 |

Notes: forward top-1 matches the target by canonical RDKit identity; no process outcome (flow, BO, PMI, cost) was enacted or claimed. Model yields and scores are model-estimated, not measured. The exact pinacol ester and exact biaryl pattern were verified at the SMILES level only — see Input specification notes for the structural caveat.
