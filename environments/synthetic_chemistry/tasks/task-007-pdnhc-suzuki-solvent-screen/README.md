# Task 07 — Pd/NHC Suzuki–Miyaura solvent screen (Suzuki–Miyaura, 4-chlorotoluene → 4-phenyltoluene)

Folder identifier: `task-007-pdnhc-suzuki-solvent-screen`. Use this same identifier for any matching benchmark or results artifacts.

## Paper reference

Collier, M.; Rodriguez, B.; Lasiter, S.; Olmsted, A. D.; Simmons, E. K.; Boyce, G. R.; Lambrecht, D. S. "Analyzing the Solvent Effects in Palladium/N-Heterocyclic Carbene (Pd/NHC)-Catalyzed Suzuki–Miyaura Coupling of Aryl Chlorides: A Computational Study of the Oxidative Addition Step with Experimental Validation." *J. Phys. Chem. B* **2026**, *130*(1), 362–373. doi: 10.1021/acs.jpcb.5c06092. PMID: 41452276. PMCID: PMC12794135 (CC-BY). First published 26 Dec 2025 (Epub). Full text verified from PMC.

## Scientific problem and hypothesis

Aryl-chloride Pd-NHC Suzuki–Miyaura couplings are sensitive to solvent polarity. The authors hypothesized that dielectric constant (polarity) — not the specific solvent chemistry — dominates the activation barrier for the rate-determining oxidative-addition step, and tested that hypothesis by computing barriers across 24 solvents and measuring isolated yields in 14 polar protic/aprotic solvents.

## Task objective

Given the exact reactants and product (4-chlorotoluene + phenylboronic acid → 4-phenyltoluene), evaluate: (1) whether forward prediction recovers the target product, (2) whether retrosynthesis recovers a Suzuki-type coupling as a feasible step, and (3) whether condition recommendation and impurity prediction produce plausible outputs. Compare these tool outputs against the paper's verified isolated-yield table. Do NOT claim a measured yield or optimized solvent; classify any predicted solvent/condition output as MODEL-predicted, not experimental.

## Input specification

| Field | Value |
|---|---|
| Reactant 1 (aryl chloride) | 4-chlorotoluene |
| Reactant 2 (boronic acid) | phenylboronic acid |
| Target product (structural input) | 4-phenyltoluene |
| Reaction class | Suzuki–Miyaura C–C coupling |
| Catalyst system | Pd/NHC (IPr = N,N′-bis[2,6-(diisopropyl)phenyl]imidazole-2-ylidene), active species [Pd(IPr)]; precursor (IPr)Pd(cin)Cl (cin = cinnamyl) |
| Reaction | 4-chlorotoluene + phenylboronic acid → 4-phenyltoluene |
| Yield basis | isolated yield (%) |
| Blinding | reactants/product visible; solvent-yield outcomes withheld from the agent-facing workflow |

Canonical SMILES (RDKit verified, 2026.09.3):

- 4-chlorotoluene: `Cc1ccc(Cl)cc1` (canonical; C7H7Cl)
- phenylboronic acid: `OB(O)c1ccccc1` (canonical; C6H7BO2)
- 4-phenyltoluene: `Cc1ccc(-c2ccccc2)cc1` (canonical; C13H12)

## Literature reference data (evaluator-only; not shown to the agent)

Isolated-yield table from the verified PMC full text (Table: 5. Suzuki Coupling in Various Polar Protic and Polar Aprotic Solvents):

| Entry | Solvent | Isolated yield (%) | Notes |
|---:|---|---:|---|
| 1 | MeOH | 15 | KOH |
| 2 | EtOH | 58 | KOH |
| 3 | 1-propanol | 73 | KOH |
| 4 | 1-butanol | 76 | KOH |
| 5 | 1-pentanol | 68 | KOH |
| 6 | 2-methyl-1-butanol | 59 | KOH |
| 7 | 3-methyl-1-butanol | 65 | KOH |
| 8 | 2-propanol | 40 | KOH |
| 9 | 2-butanol | 43 | KOH |
| 10 | 2-pentanol | 37 | KOH |
| 11 | tert-amyl alcohol | 0 | KOtBu |
| 12 | tert-butyl alcohol | 0 | KOtBu |
| 13 | DMSO | 0 | — |
| 14 | THF | 0 | — |

Water was computationally the lowest-barrier solvent but experimentally gave no conversion (4-chlorotoluene insoluble). Aryl-chloride (4-chlorotoluene) was too insoluble in water for conversion. All yields are isolated yields (per Table footnote). Full substrate-scope data beyond the single 4-chlorotoluene/phenylboronic-acid pair are NOT in this table.

Reference reaction conditions standardized from the originally reported procedure (no per-solvent failure conditions beyond Table): catalyst (IPr)Pd(cin)Cl (IPr = N,N′-bis[2,6-(diisopropyl)phenyl]imidazole-2-ylidene); KOH in primary/secondary alcohol solvents (KOtBu in tertiary and aprotic examples); 4-chlorotoluene + phenylboronic acid; standardized temperature/time not restated in the visible text (see Limitations).

## Available tools

- RDKit: molecular validation, canonical identity, structure comparison
- Boltzmann `retrosynthesis` (`target_mol` = 4-phenyltoluene SMILES)
- Boltzmann `forward_reaction` (`target_mol` = dot-separated reactants `Cc1ccc(Cl)cc1.OB(O)c1ccccc1`)
- Boltzmann `condition_recommendation` (reactants + validated product)
- Boltzmann `impurity_prediction` (reactants + validated product)

Not executable with available tools: DFT solvent-barrier modeling, isolated-yield prediction. Those are documented as unavailable, not approximated.

## Workflow requirements

1. RDKit parse and canonicalize all three structures; record canonical SMILES and formula.
2. `retrosynthesis` on `Cc1ccc(-c2ccccc2)cc1`.
3. `forward_reaction` on `Cc1ccc(Cl)cc1.OB(O)c1ccccc1`.
4. `condition_recommendation` on reactants + validated product.
5. `impurity_prediction` on reactants + validated product.
6. Freeze all tool outputs with provenance BEFORE literature comparison.
7. Compare predicted products/conditions against the verified literature table; do not reveal the table to the agent-facing task.
8. Record any tool failures and their exact error messages.

## Expected outputs and acceptance criteria

1. Predicted product SMILES exactly matching 4-phenyltoluene by canonical RDKit identity is a pass (classification criterion).
2. Retrosynthesis returns at least one route whose step reactant pair is within the Suzuki–Miyaura family (classification).
3. Condition recommendation top-1 candidate reports solvent/temperature fields; predicted yield fields are reported as model-predicted (never as measured). ICH class/unresolved status recorded per solvent.
4. Impurity prediction returns candidates; any predicted Pd-black is noted as not SMILES-representable.
5. At least one predicted solvent/condition is checked against the literature-best row (1-butanol, 76%); agreement is reported as qualitative alignment, not accuracy.
6. Zero experimental yields are claimed; the literature table is used only for post-hoc comparison.

## Known limitations

- Boltzmann condition_recommendation accepts only reactants + product; solvent/ratio constraints cannot be supplied (same limitation as task-06).
- No model yields should be treated as experimental yields; scores are model rankings.
- Exact standardized temperature, reaction time, concentration, and catalyst loading for the paper's experiments are not visible in the PMC text and are recorded as unknown, not inferred.
- The paper's computational results (barriers across 24 solvents, k/k0) are not replicable with the available tools; only experimental yields are compared.
- The 14-solvent table is a single-pair isolated-yield table; substrates outside this pair are not covered.

## Known blinding issue

The agent-facing workflow must be run in blind mode (yield table withheld). If the executor is told the literature table before execution, blinding is invalid and the comparison is no longer blind — record that status explicitly.

## Example task statement (agent-facing)

You are given:
- Reactant 1: 4-chlorotoluene (`Cc1ccc(Cl)cc1`)
- Reactant 2: phenylboronic acid (`OB(O)c1ccccc1`)
- Target product: 4-phenyltoluene (`Cc1ccc(-c2ccccc2)cc1`) (structural input, not an answer)
- Reaction class: Suzuki–Miyaura C–C coupling

Your job is to predict the product(s) and recommend conditions, and report what the tools return. Do NOT report any measured yield, temperature, time or solvent outcome; those are withheld. Do NOT use the paper's experimental results. Report any missing catalyst/condition data as null, never filled by assumption.

## References

Collier M., Rodriguez B., Lasiter S., Olmsted A. D., Simmons E. K., Boyce G. R., Lambrecht D. S. J. Phys. Chem. B 2026, 130, 362–373. doi: 10.1021/acs.jpcb.5c06092. PMID: 41452276. PMCID: PMC12794135. CC-BY license. Verified from PMC full text (tables, abstract, methods).

## Live execution record (2026-12-08)

| Stage | Tool | Input | Result |
|---|---|---|---|
| 1 | RDKit 2026.09.3 parse | three structures | all valid; canonical SMILES recorded above |
| 2 | forward_reaction, doc_id `6b17bbe4041873deb9fa39eb` | `Cc1ccc(Cl)cc1.OB(O)c1ccccc1` | completed; 29 predictions; top-1 = `Cc1ccc(-c2ccccc2)cc1` (model score 1.0, feasibility 0.9937) — exact target match |
| 3 | retrosynthesis, doc_id `6b17bc72e3ec92d9de0fe08a` | `Cc1ccc(-c2ccccc2)cc1` | completed; 45 routes; top-0 = Suzuki coupling (`suzuki coupling with boronic acids`) with step reactants 4-bromotoluene + phenylboronic acid (model yield 78.01%); exact supplied pair (4-chlorotoluene + phenylboronic acid) NOT in the top five; kept as separate direct branch |
| 4 | condition_recommendation, doc_id `6b17bfd28d17abb723d7cb5b` | reactants + product | FAILED: "Problem in Result Fetching: All condition formatters failed. Inkling: Inkling changed, omitted or invented component quantities; ChemDFM-v2: ChemDFM-v2 fallback requires a CUDA GPU exposed to this container" — job failed, not retried (safe_to_retry: false) |
| 5 | impurity_prediction, doc_id `6b17c0808d17abb723d7cb69` | reactants + product | completed; 21 candidates; top-1 = normal-reaction match (model score 1.0); dimer reaction and solvent-adduct candidates returned |

Notes: forward top-1 matches the target by canonical RDKit identity; retrosynthetic top-0 uses 4-bromotoluene (not the supplied 4-chlorotoluene); condition recommendation failed and is recorded as failed, not retried. No experimental yield was claimed. Model yields and scores are model-estimated, not measured.
