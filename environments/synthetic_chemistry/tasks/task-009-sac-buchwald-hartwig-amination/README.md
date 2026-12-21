# Task 09 — Pd1@C3N4 single-atom catalyst Buchwald–Hartwig amination (iodobenzene + morpholine → N-phenylmorpholine)

Folder identifier: `task-009-sac-buchwald-hartwig-amination`. Use this same identifier for any matching benchmark or results artifacts.

## Paper reference

Giannakakis, G.; Usteri, M. E.; Bugaev, A.; Ruiz-Ferrando, A.; Akl, D. F.; López, N.; Fantasia, S.; Püntener, K.; Pérez-Ramírez, J.; Mitchell, S. "Reactivity and Mechanism of Recoverable Pd(1)@C(3)N(4) Single-Atom Catalyst in Buchwald–Hartwig Aminations." *ACS Catalysis* **2024**, *15*(1), 284–295. doi: 10.1021/acscatal.4c05134. PMID: 39781335. PMCID: PMC11705219 (CC-BY). First published 3 Jan 2025. Verified from PMC full text.

## Scientific problem and hypothesis

Buchwald–Hartwig (BH) aminations are crucial for arylamine synthesis in many pharmaceuticals and fine chemicals, but homogeneous Pd complexes are expensive and environmentally impactful. The authors hypothesize that a well-defined heptazinic Pd1@C3N4 single-atom catalyst delivers practically relevant yields across aryl halides and amines with persistent activity and negligible leaching over several cycles, and that the Pd(II) nominal oxidation state — rather than the typical homogeneous Pd(0) chemistry — governs performance. Key hypotheses: (i) iodo compounds couple more efficiently than bromides/chlorides for halobenzenes and haloanisoles, but chlorides outperform bromides for electron-deficient aryl halides (2-chloropyridine, 4-chloro(trifluoromethyl)benzene); (ii) the ligand/host concerted role — not metal-only reactivity — governs catalysis.

## Task objective

Given the exact reactants and product (iodobenzene + morpholine → N-phenylmorpholine), evaluate: (1) whether forward prediction recovers the target arylamine, (2) whether retrosynthesis recovers a C–N coupling route with the halide and amine as step reactants, (3) whether condition recommendation produces plausible C–N coupling conditions, (4) whether impurity prediction produces plausible candidates. Compare predicted structurally-valid outputs against the paper's standardized high-throughput protocol and the reported iodobenzene + morpholine result, with all yields treated as literature reference only.

## Input specification

| Field | Value |
|---|---|
| Reactant 1 (aryl halide) | iodobenzene |
| Reactant 2 (amine) | morpholine |
| Target product (structural input) | N-phenylmorpholine |
| Reaction class | Buchwald–Hartwig C–N amination |
| Catalyst system | Pd1@C3N4 single-atom catalyst |
| Reaction | iodobenzene + morpholine → N-phenylmorpholine |
| Yield basis | isolated yield (LC–MS / GC) |
| Blinding | reactants/product visible; the standardized protocol and yields withheld from the agent-facing workflow |

Canonical SMILES (RDKit verified, 2026.09.3):

- iodobenzene: `Ic1ccccc1` (canonical; C6H5I)
- morpholine: `C1CCOCC1` (canonical; C5H10O)
- N-phenylmorpholine: `c1ccc(N2CCOCC2)cc1` (canonical; C10H13NO)

## Literature reference data (evaluator-only; not shown to the agent)

Standardized high-throughput protocol (per the paper's methods section):

- Catalyst: Pd1@C3N4 (1 mol %, 0.01 equiv Pd)
- Ligand: 0.1 equiv (e.g. RuPhos for high-throughput; PPh₃ / PCy₃ / PtBu₃·HBF₄ / RuPhos in the batch-catalysis protocol)
- Base: 3 equiv NaOtBu (or 3 equiv LiHMDS in batch), in THF (THF = 50% for LiHMDS, 25% for NaOtBu)
- Aryl halide: 1 equiv (0.25 mmol, 0.25 M solution, 0.25 mmol, 1 equiv)
- Amine: 1.5 equiv
- Solvent: 1 mL toluene or anisole (high-throughput: toluene; batch: toluene or anisole)
- Batch conditions: 900 rpm, 115 °C, 20 h (sealed vial, agitated)
- High-throughput: 96-well plate, sealed airtight under dry nitrogen atmosphere, toluene 45.90 µL
- Yields: LC–MS (percentage area of product) for high-throughput; GC for batch

Secondary reference facts:

- Pd1@C3N4 is a recoverable, recyclable heterogeneous catalyst (persistent activity, negligible leaching over several cycles).
- Reactivity trend for halobenzenes/haloanisoles: iodo > bromo > chloro (iodides couple most efficiently).
- For electron-deficient aryl halides (2-chloropyridine, 4-chloro(trifluoromethyl)benzenes), the trend is disrupted — chlorides outperform bromides.
- Pd1@C3N4 shows chemoselectivity for amines over amides.
- Nominal Pd(II) oxidation state under all coupling conditions.

The specific isolated yield for the exact iodobenzene + morpholine pair was NOT fully restated in the visible PMC text; the paper reports this as a representative high-throughput protocol (1 mL / 96-well) and a batch-catalysis protocol; the exact iodobenzene yield is not recorded here and is intentionally left as unavailable. Record this as unavailable, not inferred.

## Available tools

- RDKit: molecular validation, canonical identity
- Boltzmann `retrosynthesis` (`target_mol` = N-phenylmorpholine SMILES)
- Boltzmann `forward_reaction` (`target_mol` = dot-separated reactants `Ic1ccccc1.C1CCOCC1`)
- Boltzmann `condition_recommendation` (reactants + validated product)
- Boltzmann `impurity_prediction` (reactants + validated product)

Not executable with available tools: heterogeneous-catalyst bulk mixing, induction-time mechanistic studies, in situ XAS. Those are unavailable; do not approximate.

## Workflow requirements

1. RDKit parse and canonicalize all three structures; record canonical SMILES and formula.
2. `retrosynthesis` on `c1ccc(N2CCOCC2)cc1`.
3. `forward_reaction` on `Ic1ccccc1.C1CCOCC1`.
4. `condition_recommendation` on reactants + validated product.
5. `impurity_prediction` on reactants + validated product.
6. Freeze all tool outputs with provenance BEFORE literature comparison.
7. Compare predicted product/routes with the paper's reported reactivity trends (iodo > bromo > chloro for halobenzenes; electron-deficient aryl halide exception).
8. Do NOT use the standardized protocol or yield data during blind prediction.

## Expected outputs and acceptance criteria

1. Predicted product SMILES exactly matching N-phenylmorpholine by canonical RDKit identity is a pass.
2. Retrosynthesis returns at least one C–N route with the aryl halide and amine as step reactants.
3. Condition recommendation returns any fields the tool returns; catalyst class is not Pd1@C3N4 by default — classify as model-predicted.
4. Impurity prediction returns candidates; any Pd-black is noted as not SMILES-representable.
5. Zero experimental yields are claimed; any predicted yield is reported as model-predicted only.
6. Explicit disclosure that the chemistry is heterogeneous-catalyst recovery and not enacted by tools.

## Known limitations

- Pd1@C3N4 is a heterogeneous catalyst; Boltzmann condition_recommendation accepts only reactants + product (no catalyst loading, solvent, or temperature constraints).
- The exact iodobenzene + morpholine yield in the paper is not recorded in the visible PMC text and must remain unavailable.
- Blinding: any yield or protocol information shown to the agent voids the benchmark.

## Known blinding issue

Standard practice: agent-facing workflow runs in blind mode (protocol/yield withheld). If the agent sees the standardized protocol before execution, the benchmark is no longer blind.

## References

Giannakakis, G., Usteri, M. E., Bugaev, A., Ruiz-Ferrando, A., Akl, D. F., López, N., Fantasia, S., Püntener, K., Pérez-Ramírez, J., Mitchell, S. ACS Catal. 2024, 15(1):284-295. doi: 10.1021/acscatal.4c05134. PMID: 39781335. PMCID: PMC11705219. CC-BY license. Verified from PMC full text.

## Live execution record (2026-12-08)

| Stage | Tool | Input | Result |
|---|---|---|---|
| 1 | RDKit 2026.09.3 parse | three structures | all valid; canonical SMILES recorded above |
| 2 | forward_reaction, doc_id `6b17c8fc041873deb9fa3aca` | `Ic1ccccc1.C1CCOCC1` | completed; 32 predictions; top-1 = `c1ccc(C2CCOCC2)cc1` (model score ~0.998, feasibility 0.997) — does NOT match the target N-phenylmorpholine (`c1ccc(N2CCOCC2)cc1`); target NOT in top 2 |
| 3 | retrosynthesis, doc_id `6b17c5aa041873deb9fa3a8d` | `c1ccc(N2CCOCC2)cc1` | completed; 49 routes; top-0 = Ullmann-Goldberg (heteroatom arylation) with step reactants bromobenzene + morpholine; the exact supplied iodobenzene + morpholine pair is NOT in the top five; no route with iodo-benzene as the exact supplied reactant is listed in top 10 |
| 4 | condition_recommendation, doc_id `6b17ca264f4a80ef1c5b8634` | reactants + validated product | FAILED: "Problem in Result Fetching: All condition formatters failed. Inkling: Inkling request timed out; ChemDFM-v2: ChemDFM-v2 fallback requires a CUDA GPU exposed to this container" — job failed, not retried (safe_to_retry: false) |
| 5 | impurity_prediction, doc_id `6b17c989e3ec92d9de0fe15b` | reactants + validated product | completed; 16 candidates; top-1 = normal-reaction match (model score 1.0); biaryl/over-reaction and dimer candidates with feasibility 0.4–0.7 |

Notes: forward prediction does NOT match the target — this is a genuine tool limitation for this heteroatom-coupling pair. Retrosynthesis does NOT return the exact supplied iodobenzene + morpholine pair; the top route uses bromobenzene + morpholine under Ullmann-Goldberg. Conditions and experimental yields remain unavailable. Model scores and yields are model-estimated, not measured.
