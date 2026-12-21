# Task 16 — Ni-catalyzed cyanation of aryl electrophiles with K4[Fe(CN)6]: blind route-to-yield evaluation

Folder identifier: `task-016-nic-cyanation-blind-eval`. Use this same identifier for any matching benchmark or results artifacts.

## Paper reference

"Ni-Catalyzed Cyanation of (Hetero)Aryl Electrophiles Using the Nontoxic Cyanating Reagent K(4)[Fe(CN)(6)].". *ACS catalysis* 2025 Apr 18. doi: 10.1021/acscatal.5c00158. PMID: 40270882. PMCID: PMC12012830. Verified from PMC full text.

## Scientific problem and hypothesis

The authors hypothesize that earth-abundant Ni catalysis enables practical cyanation of (hetero)aryl electrophiles using the low-toxicity cyanide source K4[Fe(CN)6] in place of Zn(CN)2/KCN, with a weak amine base and aqueous conditions, and that electron-poor arenes react preferentially while less-activated substrates need optimization. This is a hypothesis to be tested, not an established fact.

## Task objective

Given the structural inputs below, the agent must: (1) Verify canonical identities (RDKit) of the aryl electrophile, cyanation product and cyanide source; (2) Enumerate plausible retrosynthetic routes to the target aryl nitrile and compare them against the paper's Ni-catalyzed C–CN coupling route; (3) Predict forward products from the supplied electrophile + K4[Fe(CN)6] and check whether the target nitrile is recovered; (4) Rank the paper-reported substrate classes (electron-poor > less-activated halides) against the model's predicted reactivity ordering; report all yields as literature reference only. All literature values are held evaluator-only; model outputs must be reported as predictions, never as measurements.

## Input specification

| Field | Value |
|---|---|
| Task domain | Base-metal cross-coupling |
| Source PMID | 40270882 |
| Reaction/process class | Ni-catalyzed cyanation of aryl electrophiles with K4[Fe(CN)6]: blind route-to-yield evaluation |
| Reference basis | PMC full text |
| Blinding | structural inputs visible; all literature yields/efficiency data withheld from the agent-facing workflow |

Canonical SMILES (RDKit verified, canonicalized):

- 2-bromobenzonitrile: `N#Cc1ccccc1Br` (C7H4BrN)
- 2-bromopyridine: `Brc1ccccn1` (C5H4BrN)
- bromobenzene: `Brc1ccccc1` (C6H5Br)
- 2-cyano-4'-methylbiphenyl (reference product): `Cc1ccc(-c2ccccc2C#N)cc1` (C14H11N)

## Literature reference data (evaluator-only; not shown to the agent)

Paper facts (evaluator-only): Ni catalysis with K4[Fe(CN)6] as nontoxic cyanide source; weak amine base required; aqueous-compatible conditions; electron-poor (hetero)arenes optimized first; less-activated 2-bromonaphthalene required further optimization; kinetic dependence studies reported; the classic Zn(CN)2/DMAc cyanation is the hazardous benchmark being replaced. Exact isolated yields are in the paper and Supporting Information; agents must not see them.

## Available tools

- RDKit: molecular validation, canonical identity
- Boltzmann `retrosynthesis` (`target_mol` = product/target SMILES)
- Boltzmann `forward_reaction` (`target_mol` = dot-separated reactants)

Not executable with available tools: Ni-catalyzed cyanation experiment; base/ligand condition screening; XAS/catalyst characterization. Those are unavailable; do not approximate them with other tools.

## Workflow requirements

1. RDKit-parse and canonicalize every supplied structure; record canonical SMILES and molecular formula.
2. Execute the tasks listed in the objective using only the tools marked available above.
3. Run `retrosynthesis` per the tool note above; record job identifiers and outputs verbatim.
4. Run `forward_reaction` per the tool note above; record job identifiers and outputs verbatim.
5. Freeze all tool outputs with provenance BEFORE any literature comparison.
6. Compare predicted structures/routes/analyses against the evaluator-only reference data; classify each comparison as match / mismatch / not-testable.
7. Report every unenactable capability explicitly; never fabricate experimental results, yields or efficiency numbers.

## Expected outputs and acceptance criteria

1. All supplied structures parse and canonicalize under RDKit; formulas recorded.
2. Retrosynthesis of the target nitrile returns >=1 route with the aryl electrophile as a step reactant.
3. Predicted reactivity ordering explicitly compared (match or mismatch) against the paper's electron-poor > less-activated trend.
4. No experimental yield is claimed; every yield is labeled 'literature reference (paper-reported)' or 'model-predicted'.
5. Explicit disclosure that the Ni-catalyzed cyanation itself is not enacted by the available toolset.

## Known limitations

- K4[Fe(CN)6] as an inorganic salt is not a SMILES-representable reactant; the tool interface accepts organic structures only.
- Ni/ligand/base condition space cannot be enacted by condition_recommendation, which takes only reactants + product.
- Isolated yields are paper-reported and held evaluator-only; no yield prediction is justified.

## Public tools and sources for unenacted capabilities

The Boltzmann toolset cannot enact the capabilities below, but the following publicly available tools/databases support planning, mechanism evaluation and post-hoc verification (they do not replace physical execution):

| Unenacted capability | Public tools / sources |
|---|---|
| Ni-catalyzed cyanation experiment | protocols.io (open protocol repository); Organic Syntheses / journal Supporting Information (free method texts); Reaxys / SciFinder (subscription; method & precedent lookup); Google Patents / Espacenet (free process patents) |
| base/ligand condition screening | pyDOE3 / pyDOE2 (open DoE design); Molport (free reaction/similarity search); published condition tables in paper SI |
| XAS/catalyst characterization | CCDC / PDB (crystal structures; CCDC subscription); NMRShiftDB2 / ACDE-free NMRium (open NMR data); NIST Chemistry WebBook + SDBS/AIST (free reference spectra); Materials Project / ICSD (subscription) / C2DB (open materials data); paper SI + Zenodo/Figshare (open instrument data) |

## Known blinding issue

Standard practice: agent-facing workflow runs in blind mode (evaluator-only reference data withheld). If the agent sees the reference data before execution, the benchmark is no longer blind and must be re-run.

## References

"Ni-Catalyzed Cyanation of (Hetero)Aryl Electrophiles Using the Nontoxic Cyanating Reagent K(4)[Fe(CN)(6)].". *ACS catalysis* 2025 Apr 18. doi: 10.1021/acscatal.5c00158. PMID: 40270882. PMCID: PMC12012830.
