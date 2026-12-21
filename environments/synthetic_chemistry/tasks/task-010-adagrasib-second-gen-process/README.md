# Task 10 — Adagrasib (MRTX849) second-generation synthesis audit: route redesign, condition substitution, impurity control

Folder identifier: `task-010-adagrasib-second-gen-process`. Derived from curation entry `SC07_adagrasib_second_gen_process` (`environments/Tasks/SC07_adagrasib_second_gen_process.md`). Use this same identifier for any matching benchmark or results artifacts.

## Paper reference

Chen, C. Y.; Lu, Z.; Scattolin, T.; Chen, C.; Gan, Y.; McLaughlin, M.; et al. "Synthesis of Adagrasib (MRTX849), a Covalent KRAS(G12C) Inhibitor Drug for the Treatment of Cancer." *Organic Letters* **2023**, *25*(6), 944–949. doi: 10.1021/acs.orglett.2c04266. PMID: 36723667. PMCID: PMC9942190. Verified from PMC full text on 2026-12-08.

## Scientific problem and hypothesis

Adagrasib is a covalent KRAS(G12C) inhibitor whose manufacturing route matters at commercial scale. The paper presents an improved, cost-effective synthesis built around: a five-step route to the piperazine-containing acid fragment (starting from a bromoketone building block, an amine-substitution step, and an amide-coupling/ester-hydrolysis sequence), a two-step assembly of the chiral pyridinol fragment, a late-stage T3P-mediated amide coupling with the acrylamide warhead, and a telescoped final salt-formation/isolation sequence. The paper reports the improved sequence reaches multihundred-gram scale with substantially fewer steps and reagent-cost reductions versus the earlier route.

Key hypotheses to test (as stated in the paper's introduction/schemes, not invented here): (i) the redesigned route shortens the longest linear sequence and removes expensive/late-stage intermediates; (ii) T3P-mediated coupling replaces the original coupling chemistry for the final amide; (iii) the route tolerates scale (multihundred-gram demonstrated).

## Task objective

Given only the target structure (adagrasib) and a blinded summary of the first-generation route's pain points, the agent scientist must:

1. **Route redesign (retrosynthesis):** propose ≥ 3 alternative disconnections/reagent sets for the expensive or low-yielding transformations; rank by predicted step economy and cost.
2. **Reagent/solvent substitution:** for each retained step, identify high-cost/hazardous reagents and propose cheaper/greener equivalents (condition tool output, cost-constrained interpretation).
3. **Impurity control:** predict the process impurity profile of the redesigned route — flag genotoxic/mutagenic-alert impurities (e.g., alkyl sulfonate or azide risks where such chemistry appears), late-stage impurity carryover, and crystallization purge capability.
4. **Purification/isolation:** propose isolation strategy per intermediate (crystallization vs. chromatography-free telescoping).

## Input specification

| Field | Value |
|---|---|
| Target (structural input) | adagrasib (MRTX849) |
| Reaction class | multistep API synthesis; late-stage amide coupling; SNAr; salt formation |
| Yield basis | literature reference only (paper-reported); NOT measured here |
| Blinding | target visible; the paper's route details, yields and impurity register withheld from the agent-facing workflow |

Canonical SMILES (RDKit 2026.09.3 verified, 2026-12-08; PubChem canonical identity):

- adagrasib (MRTX849): `C=C(F)C(=O)N1CCN(c2nc(OCC3CCCN3C)nc3c2CCN(c2cccc4cccc(Cl)c24)C3)CC1CC#N` (C32H35ClFN7O2, MW ≈ 604.1)

## Literature reference data (evaluator-only; not shown to the agent)

Verified from the paper (PMC9942190) on 2026-12-08:

- The paper presents an improved, cost-effective synthesis of adagrasib demonstrated at **multihundred-gram scale**.
- **Sulfone route (Scheme 5):** oxidation of the in-situ-generated sodium salt 15a to sulfone 13a proceeded in **94% yield** (multihundred-gram scale, K3PO4, acetonitrile–water, 10 °C, acid quench → direct crystallization). Sulfone 13a then undergoes SNAr with prolinol 14.
- **Chloropyrimidine alternative (Scheme 6):** triphosgene chlorination of 18 → 13b in **81% yield**; SNAr with prolinol 14 → compound 11 in **79% yield** (better atom economy, complementary to sulfone route).
- **Intermediate 9 assembly (Scheme 7):** activation of the OH in 11 via Tf2O or PhNTf2 followed by SNAr displacement → intermediate 9 in **70%** and **78%** yield respectively. With 2-nitrobenzenesulfonate (Scheme 8), the telescoped activation–SNAr process afforded 9 in **90% yield** with excellent purity.
- **Final amidation:** T3P (n-propanephosphonic acid anhydride)-mediated amidation of 9 with sodium acrylate 10 afforded adagrasib (1) in **85% yield**. Using sodium acrylate 10 instead of the free acid minimized acrylamide decomposition.
- Impurity discussion centers on late-stage acrylamide-warhead stability (the sodium-acrylate trick) and sulfonate/alkyl-sulfonate genotoxic-alert chemistry in the activation step. Any specific impurity structure claimed by the agent must be flagged as model-predicted, not paper-verified.

## Available tools

- RDKit: molecular validation, canonical identity
- Boltzmann `retrosynthesis` (`target_mol` = adagrasib SMILES)
- Boltzmann `forward_reaction` (`target_mol` = dot-separated reactants for any chosen coupling step)
- Boltzmann `condition_recommendation` (reactants + validated product)
- Boltzmann `impurity_prediction` (reactants + validated product)

Not executable with available tools: scale-up engineering, crystallization process design, cost-of-goods modelling, salt-form selection. Those are unavailable; do not approximate.

## Workflow requirements

1. RDKit parse and canonicalize adagrasib; record canonical SMILES and formula.
2. `retrosynthesis` on the adagrasib SMILES; extract ≥ 3 disconnections; rank by step economy.
3. Choose one retained coupling step; `forward_reaction` on its reactants; `condition_recommendation` on the same pair; `impurity_prediction` on the same pair.
4. Freeze all tool outputs with provenance BEFORE literature comparison.
5. Compare predicted routes/impurities with the paper's reported strategy (T3P coupling; five-step sequence; multihundred-gram scale) — as qualitative comparison only.
6. Do NOT use the paper's per-step yields or impurity register during blind prediction.

## Expected outputs and acceptance criteria

1. Predicted product SMILES exactly matching adagrasib by canonical RDKit identity is a pass.
2. Retrosynthesis returns ≥ 1 route with the acrylamide warhead disconnection (amide bond) among the proposed alternatives.
3. Condition recommendation returns any fields the tool returns; reagent suggestions are model-predicted, not paper-verified.
4. Impurity prediction returns candidates; any warhead-related (acrylamide) impurity is noted as model-predicted.
5. Zero experimental yields are claimed; any predicted yield is reported as model-predicted only.
6. Explicit disclosure that scale-up, crystallization and cost-of-goods claims are not enacted by the tools.

## Known limitations

- Boltzmann tools accept single reactant/product pairs; multistep route design must be decomposed by the agent.
- The paper's per-step yield table is in the source; this README intentionally does not restate numeric yields to avoid leakage — re-verify from PMC9942190 before scoring.
- Blinding: any route/yield/impurity information shown to the agent voids the benchmark.

## Known blinding issue

Standard practice: agent-facing workflow runs in blind mode (paper route/yield/impurity withheld). If the agent sees the paper's scheme details before execution, the benchmark is no longer blind.

## References

Chen, C. Y., Lu, Z., Scattolin, T., Chen, C., Gan, Y., McLaughlin, M., et al. Org. Lett. 2023, 25(6):944-949. doi: 10.1021/acs.orglett.2c04266. PMID: 36723667. PMCID: PMC9942190. Verified from PMC full text.

Curation entry: `environments/Tasks/SC07_adagrasib_second_gen_process.md` (this task instantiates it).