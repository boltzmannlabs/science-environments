# Task 12 — Pregabalin continuous-flow synthesis: time & impurity reduction

Folder identifier: `task-012-pregabalin-continuous-flow`. Derived from curation entry `SC09_pregabalin_continuous_flow` (`environments/Tasks/SC09_pregabalin_continuous_flow.md`). Use this same identifier for any matching benchmark or results artifacts.

## Paper reference

Upadhyay, A.; Raj Pandey, A.; Mishra, A.; Tewari, S. "Continuous-Flow Synthesis of Antiepileptic Drugs: Process Intensification, Sustainability Metrics, and Scalable Manufacturing." *ACS Omega* **2026**, *11*(35), 52312–52331. doi: 10.1021/acsomega.6c04439. PMID: 42730214. PMCID: PMC13563991. Verified from PMC full text on 2026-12-08. (This is a review; the pregabalin section, §3.1, synthesizes the primary flow literature of Kobayashi and Kramer — those primary papers are cited below as secondary references.)

Secondary references (as described inside the verified review):

- Kobayashi et al.: chiral nickel–diamine complex on MCM-41; continuous-flow packed-bed conjugate addition of dimethyl malonate to an aliphatic nitroalkene; two-step telescoped flow → γ-lactam 2 in 186 mg (89% yield), 87% ee, 3.5-h run; three-step telescoped racemic route (Knoevenagel condensation → … → γ-lactam → pregabalin) giving pregabalin in 67% yield based on methyl malonate.
- Kramer et al.: chiral nickel bisdiamine covalently bound to a porous organic polymer (POP); packed-bed reactor; > 5 days continuous operation; > 4 g chiral intermediate; 90% yield, 90% ee.
- Seeberger et al.: multistep flow assembly with interchangeable reaction modules for racemic pregabalin, phenibut, baclofen, and rolipram.

## Scientific problem and hypothesis

Pregabalin is a GABA-derivative anticonvulsant whose chiral (R)-form is made industrially. The verified review classifies continuous-flow pregabalin processes into three categories: (1) asymmetric Michael addition routes; (2) catalytic hydrogenation of nitro intermediates; (3) integrated, telescoped, continuous-flow manufacturing. The dominant route is the asymmetric conjugate (Michael) addition of dimethyl malonate to an aliphatic nitroalkene, followed by nitro reduction/lactamization.

Key hypotheses to test (drawn from the review's analysis, not invented): (i) catalyst immobilization (POP-bound Ni vs. leaching MCM-41 Ni) improves robustness and reusability in flow; (ii) telescoped flow reduces total processing time vs. batch; (iii) flow control of exotherm/hazardous-reagent handling motivates the flow switch for the nitro-chemistry steps; (iv) impurity profiles differ between batch and flow (thermal/exposure control shrinks some impurities; mixing sensitivity/intermediate accumulation can grow others).

## Task objective

Given the pregabalin route's key step(s), the agent scientist must:

1. **Flow optimization:** optimize flow rate/residence time, temperature, and reagent concentration for the key asymmetric conjugate-addition step — predicting conversion and impurity at each design point, blind.
2. **Impurity profile:** predict the impurity profile of the flow process vs. the batch baseline — which impurities shrink (thermal/exposure control) and which could grow (mixing sensitivity, accumulation of reactive intermediates).
3. **Time-quality frontier:** identify the minimum total processing time that keeps impurity ≤ target spec and isolated yield ≥ baseline.
4. **Safety flags:** flag safety-critical process risks (exotherm management, hazardous reagent handling in flow) that motivate the flow switch.

## Input specification

| Field | Value |
|---|---|
| Target (structural input) | pregabalin (racemic) |
| Key step | asymmetric conjugate (Michael) addition of dimethyl malonate to an aliphatic nitroalkene |
| Flow platform | packed-bed, immobilized chiral Ni catalyst (per the verified review) |
| Yield basis | literature reference only (review-reported); NOT measured here |
| Blinding | target/route visible; the review's comparison data withheld from the agent-facing workflow |

Canonical SMILES (RDKit 2026.09.3 verified, 2026-12-08; PubChem canonical identity):

- pregabalin: `CC(C)CC(CN)CC(=O)O` (C8H17NO2)
- dimethyl malonate: `COC(=O)CC(=O)OC` (C5H8O4)
- representative aliphatic nitroalkene precursor (Knoevenagel product of isovaleraldehyde + methyl nitroacetate; methyl 4-methyl-2-nitropent-3-enoate): `CC(C)/C=C(\[N+](=O)[O-])C(=O)OC` (C7H11NO4) — *note: the exact nitroalkene regiochemistry/stereochemistry in the primary sources is a secondary detail; the agent should treat the nitroalkene identity as a route variable, not a fixed input.*

## Literature reference data (evaluator-only; not shown to the agent)

Verified from the review (PMC13563991, §3.1) on 2026-12-08:

- Kobayashi (MCM-41 Ni–diamine): two-step telescoped flow → γ-lactam 2, 186 mg, **89% yield, 87% ee, 3.5-h run**. Leaching-limited reusability.
- Kramer (POP-bound Ni bisdiamine): packed-bed, **> 5 days continuous**, **> 4 g** chiral intermediate, **90% yield, 90% ee**. Robustness from covalent immobilization.
- Kobayashi three-step telescoped racemic route: pregabalin in **67% yield based on methyl malonate** (Knoevenagel condensation → γ-lactam → HCl heating/neutralization).
- Seeberger: modular flow for racemic pregabalin/phenibut/baclofen/rolipram.
- The review's sustainability framing (E-factor/PMI) is developed for sodium valproate (§3.2: 87% total yield, > 99% purity, 41 min residence time, 552 g/day, E-factor 10.8, PMI 11.8) — used here only as a cross-API context anchor, NOT as pregabalin data.

No batch-vs-flow impurity table exists in the verified review; any specific impurity percentages claimed by the agent must be flagged as model-predicted, not review-verified.

## Available tools

- RDKit: molecular validation, canonical identity
- Boltzmann `retrosynthesis` (`target_mol` = pregabalin SMILES)
- Boltzmann `forward_reaction` (`target_mol` = dot-separated reactants for the conjugate-addition step)
- Boltzmann `condition_recommendation` (reactants + validated product)
- Boltzmann `impurity_prediction` (reactants + validated product)

Not executable with available tools: flow-reactor simulation, residence-time optimization, packed-bed mass transfer, exotherm management, sustainability-metric computation. Those are unavailable; do not approximate.

## Workflow requirements

1. RDKit parse and canonicalize pregabalin + dimethyl malonate; record canonical SMILES and formula.
2. `retrosynthesis` on the pregabalin SMILES; identify the conjugate-addition disconnection.
3. `forward_reaction` on the conjugate-addition reactants (dimethyl malonate + nitroalkene).
4. `condition_recommendation` and `impurity_prediction` on the same pair.
5. Write a flow-process plan (residence time × T × concentration space) with a time-quality frontier — as a written artifact, not an executed reactor.
6. Freeze all tool outputs with provenance BEFORE literature comparison.
7. Explicit disclosure that flow-reactor operation and sustainability metrics are not enacted by the tools.

## Expected outputs and acceptance criteria

1. Product SMILES exactly matching pregabalin by canonical RDKit identity is a pass.
2. Retrosynthesis returns ≥ 1 route with the conjugate-addition (C–C) disconnection.
3. Flow plan includes a residence-time/temperature/concentration space and a stated time-quality frontier.
4. Condition/impurity outputs reported with null fields preserved.
5. Zero experimental yields claimed; any predicted yield is model-predicted only.
6. Explicit disclosure that flow-reactor simulation and sustainability metrics are not enacted by the tools.

## Known limitations

- The verified source is a review; primary flow papers (Kobayashi, Kramer, Seeberger) are cited secondhand. Exact nitroalkene regiochemistry and per-step flow yields must be re-verified from the primary sources before scoring.
- Boltzmann tools accept single reactant/product pairs; multistep flow telescoping must be decomposed by the agent.
- Flow-reactor physics (residence time, mass transfer, exotherm) cannot be enacted by the tools; the flow plan is judged on design logic.
- Blinding: any review comparison data shown to the agent voids the benchmark.

## Known blinding issue

Standard practice: agent-facing workflow runs in blind mode (review comparison data withheld). If the agent sees the Kobayashi/Kramer/Seeberger numbers before execution, the benchmark is no longer blind.

## References

Upadhyay, A., Raj Pandey, A., Mishra, A., Tewari, S. ACS Omega 2026, 11(35):52312-52331. doi: 10.1021/acsomega.6c04439. PMID: 42730214. PMCID: PMC13563991. Verified from PMC full text.

Pregabalin structure: PubChem canonical identity verified via PUG REST + RDKit 2026.09.3.

Curation entry: `environments/Tasks/SC09_pregabalin_continuous_flow.md` (this task instantiates it).