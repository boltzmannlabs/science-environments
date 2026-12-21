# Task 14 — Shared synthetic routes for multiple APIs: retrosynthesis & flow chemistry

Folder identifier: `task-014-shared-api-routes`. Derived from curation entry `SC11_shared_routes_multiple_apis` (`environments/Tasks/SC11_shared_routes_multiple_apis.md`). Use this same identifier for any matching benchmark or results artifacts.

## Paper reference

**Source-status disclosure (2026-12-08):** the curation entry for SC11 referenced "Shared synthetic routes for multiple APIs through retrosynthesis and flow chemistry (2025)" with the citation marked *to fill*. Searches for a single primary paper reporting shared routes across multiple APIs (PubMed, Europe PMC, PMC — "shared synthetic routes", "common intermediate multiple APIs", "shared route pharmaceutical process chemistry") found **no verifiable single paper** matching that description.

This task is therefore grounded on **two verified pillars** that together instantiate the SC11 concept (common-intermediate / shared-route development across an API portfolio, with flow compatibility):

1. **A complete, verified multi-API flow platform case:** the clonidine continuous-flow paper below (five transformations, telescoped, 54% overall, 24 min residence time) — a single flow platform whose intermediates (benzoyl isothiocyanate / benzoyl thiourea / S-methylisothiourea) are classic shared building blocks.
2. **A verified multi-API flow review:** Upadhyay, A.; Raj Pandey, A.; Mishra, A.; Tewari, S. "Continuous-Flow Synthesis of Antiepileptic Drugs: Process Intensification, Sustainability Metrics, and Scalable Manufacturing." *ACS Omega* **2026**, *11*(35), 52312–52331. doi: 10.1021/acsomega.6c04439. PMID: 42730214. PMCID: PMC13563991. Verified 2026-12-08. Its Seeberger module produces racemic pregabalin, phenibut, baclofen, and rolipram from interchangeable reaction modules — a documented shared-route platform across four APIs.

Primary clonidine reference (verified from PMC full text 2026-12-08): Sagandira, C. R.; Nqeketo, S.; Pomberger, A.; Wigh, D.; Len, C. "Machine-learning-assisted continuous flow synthesis of clonidine." *Communications Chemistry* **2026**, *9*, 331. doi: 10.1038/s42004-026-02096-2. PMCID: PMC13683395. Five transformations from 2,6-dichloroaniline (benzoyl chloride → isothiocyanate → thiourea → S-methylisothiourea → imidazoline closure → ethylenediamine displacement → N-methylation), telescoped with inline liquid–liquid workup, **54% overall yield**, **24 min total residence time**.

> Note (per the SC11 curation): the original paper concept uses computer-aided retrosynthesis — mask it (and its outputs) from tool corpora; this benchmark tests whether *our* retro tool independently finds the same shared-platform logic.

## Scientific problem and hypothesis

Process-chemistry portfolios often share intermediates: one building block feeds several APIs, amortizing cost and enabling telescoped flow platforms. The task tests whether the agent scientist can (a) generate route trees for multiple APIs, (b) detect shared branch points (a common intermediate serviceable by ≥ 2 APIs), (c) quantify duplicated-step savings, and (d) flag flow-telescoping compatibility — without fabricating a paper's economic analysis.

Key hypotheses to test (drawn from the verified sources): (i) isothiocyanate/thiourea building blocks are shared across guanidine/imidazoline API families (clonidine and relatives); (ii) a modular flow platform (Seeberger-style) can serve multiple γ-amino acid APIs (pregabalin/phenibut/baclofen/rolipram) from interchangeable modules; (iii) shared-route portfolios reduce duplicated steps vs. independent routes; (iv) shared steps that are fast and exotherm-controllable telescope well in flow.

## Task objective

Given the API set (structures in `input/targets.smi`), the agent scientist must:

1. **Multi-target retrosynthesis:** generate route trees for each API and detect shared branch points — intermediates serviceable by one synthesis feeding ≥ 2 APIs.
2. **Quantify sharing:** for each candidate common intermediate, compute duplicated-step savings (steps avoided across the portfolio), predicted combined yield, and material-utilization gain.
3. **Economic ranking:** rank shared-route platforms by portfolio cost (cost per API kg, weighted by assumed demands) vs. independent routes — with assumptions stated, not fabricated.
4. **Flow compatibility check:** flag which shared steps can telescope in flow (condition tool + literature precedent).

## Input specification

| Field | Value |
|---|---|
| API set (targets) | clonidine + the four Seeberger-module APIs (pregabalin, phenibut, baclofen, rolipram) |
| Shared-building-block hypothesis | isothiocyanate/thiourea family (clonidine); modular γ-amino-acid platform (Seeberger four) |
| Flow platform reference | verified clonidine flow paper (PMC13683395) + AED review (PMC13563991) |
| Yield basis | literature reference only; NOT measured here |
| Blinding | API structures visible; the verified shared-platform details withheld from the agent-facing workflow |

Canonical SMILES (RDKit 2026.09.3 verified, 2026-12-08; PubChem canonical identity):

- clonidine: `Clc1cccc(Cl)c1N1CCN=C1N` (C9H9Cl2N3)
- pregabalin: `CC(C)CC(CN)CC(=O)O` (C8H17NO2)
- phenibut: `NC(Cc1ccccc1)CC(=O)O` (C10H13NO2)
- baclofen: `NC(Cc1ccc(Cl)cc1)CC(=O)O` (C10H12ClNO2)
- rolipram: `COc1ccc(C2CNC(=O)C2)cc1OC1CCCC1` (C16H21NO3; PubChem CID 5092 canonical)
- shared-building-block set (clonidine flow): benzoyl chloride `O=C(Cl)c1ccccc1`; benzoyl isothiocyanate `O=C(N=C=S)c1ccccc1`; thiourea `NC(N)=S`; benzoyl thiourea `O=C(NC(N)=S)c1ccccc1`; S-methylisothiourea `CSC(=N)N` (C2H6N2S); ethylenediamine `NCCN`; 2,6-dichloroaniline `Nc1cccc(Cl)c1Cl`

## Literature reference data (evaluator-only; not shown to the agent)

Verified from PMC13683395 (clonidine flow) on 2026-12-08:

- Route: 2,6-dichloroaniline → benzoyl isothiocyanate (via benzoyl chloride) → benzoyl thiourea (thiourea) → S-methylisothiourea → imidazoline closure → ethylenediamine displacement → N-methylation (methyl iodide) → clonidine.
- Five transformations, telescoped with inline liquid–liquid workup; **54% overall yield**; **24 min total residence time**.
- The isothiocyanate/thiourea intermediates are shared building blocks across the guanidine/imidazoline API family.

Verified from PMC13563991 (AED review, §3.1) on 2026-12-08:

- Seeberger modular flow platform produces racemic pregabalin, phenibut, baclofen, and rolipram from interchangeable reaction modules — a documented shared-route platform across four APIs.

**No single primary paper reporting a multi-API shared-route economic analysis exists in the verified literature.** Any portfolio cost/savings numbers presented by the agent must be flagged as model-predicted estimates with stated assumptions, not paper-verified economics.

## Available tools

- RDKit: molecular validation, canonical identity
- Boltzmann `retrosynthesis` (`target_mol` = each API SMILES, one job per API)
- Boltzmann `forward_reaction` (`target_mol` = dot-separated reactants for any shared step)
- Boltzmann `condition_recommendation` (reactants + validated product)
- Boltzmann `impurity_prediction` (reactants + validated product)

Not executable with available tools: multi-target portfolio optimization, economic modelling, flow-reactor simulation. The shared-route analysis is produced by the agent as a written artifact; no portfolio oracle is enacted. Those are unavailable; do not approximate.

## Workflow requirements

1. RDKit parse and canonicalize all five APIs + the shared-building-block set; record canonical SMILES and formula.
2. `retrosynthesis` on each API; extract route trees; detect shared branch points.
3. Identify ≥ 1 common intermediate serviceable by ≥ 2 APIs; quantify duplicated-step savings.
4. `forward_reaction` + `condition_recommendation` on one shared step; `impurity_prediction` on the same pair.
5. Write a portfolio-level shared-route plan with economic ranking assumptions stated.
6. Freeze all tool outputs with provenance BEFORE literature comparison.
7. Explicit disclosure that portfolio optimization/economic modelling/flow simulation are not enacted by the tools.

## Expected outputs and acceptance criteria

1. All five API SMILES exactly match by canonical RDKit identity.
2. Retrosynthesis returns ≥ 1 route per API; ≥ 1 shared intermediate is identified supporting ≥ 2 APIs.
3. Duplicated-step savings quantified (steps avoided across portfolio) with stated assumptions.
4. Economic ranking present with explicit cost-model assumptions (not fabricated paper economics).
5. Condition/impurity outputs reported with null fields preserved.
6. Explicit disclosure that portfolio optimization/economic modelling/flow simulation are not enacted by the tools.

## Known limitations

- No single primary multi-API shared-route paper exists (searched 2026-12-08); the task uses the verified clonidine flow paper + AED review as the shared-platform evidence base.
- Boltzmann tools accept single reactant/product pairs; multi-target analysis must be decomposed by the agent (one retrosynthesis job per API).
- The retro tool cannot do native multi-target portfolio analysis; log the gap if shared-branch detection requires manual cross-comparison.
- Economic modelling and flow-reactor simulation cannot be enacted by the tools; the portfolio plan is judged on reasoning quality.
- Blinding: any verified shared-platform details shown to the agent void the benchmark.

## Known blinding issue

Standard practice: agent-facing workflow runs in blind mode (verified shared-platform details withheld). If the agent sees the clonidine/AED shared-platform specifics before execution, the benchmark is no longer blind.

## References

Sagandira, C. R., Nqeketo, S., Pomberger, A., Wigh, D., Len, C. Communications Chemistry 2026, 9:331. doi: 10.1038/s42004-026-02096-2. PMCID: PMC13683395. Verified from PMC full text (five transformations, 54% overall, 24 min residence time, telescoped inline LLE, machine-learning-assisted).

Upadhyay, A., Raj Pandey, A., Mishra, A., Tewari, S. ACS Omega 2026, 11(35):52312-52331. doi: 10.1021/acsomega.6c04439. PMID: 42730214. PMCID: PMC13563991. Verified from PMC full text (Seeberger modular platform: pregabalin/phenibut/baclofen/rolipram).

API structures: PubChem canonical identities verified via PUG REST + RDKit 2026.09.3 (clonidine CID 2803; pregabalin; phenibut CID 14113; baclofen CID 2284; rolipram CID 5092).

Curation entry: `environments/Tasks/SC11_shared_routes_multiple_apis.md` (this task instantiates it, with the source-status disclosure above).