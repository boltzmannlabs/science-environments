# Task 43 — End-functionalized biobased aliphatic polyesters: emission/thermal property-reasoning audit

Folder identifier: `task-043-biobased-polyester-endgroup`. Use this same identifier for any matching benchmark or results artifacts.

## Paper reference

"End-Functionalized Biobased Aliphatic Polyesters Exhibiting Unique Emission/Thermal Properties.". *ACS polymers Au* 2025 Jun 11. doi: 10.1021/acspolymersau.5c00016. PMID: 40519944. PMCID: PMC12163942. Grounded via PubMed abstract and metadata (full text not accessible at authoring time; limitation disclosed in Known limitations).

## Scientific problem and hypothesis

The authors hypothesize that end-functionalization of biobased aliphatic polyesters tunes emission and thermal properties, enabling property-specific materials from a bio-based monomer pool. Hypothesis to be tested.

## Task objective

Given the structural inputs below, the agent must: (1) Verify canonical identities of the biobased diol/diacid monomers and the polyester repeat unit; (2) Reason about how end-group identity affects thermal transitions (Tg, Tm) and emission, comparing with the paper's structure-property set; (3) Enumerate synthesis-route liabilities (monomer purity, polydispersity, end-group fidelity) with plausibility labels; (4) Assess which polymer-design parameters are tool-representable versus unenactable. All literature values are held evaluator-only; model outputs must be reported as predictions, never as measurements.

## Input specification

| Field | Value |
|---|---|
| Task domain | Polymer materials / sustainability |
| Source PMID | 40519944 |
| Reaction/process class | End-functionalized biobased aliphatic polyesters: emission/thermal property-reasoning audit |
| Reference basis | PubMed abstract + metadata |
| Blinding | structural inputs visible; all literature yields/efficiency data withheld from the agent-facing workflow |

Canonical SMILES (RDKit verified, canonicalized):

- 1,3-propanediol (diol model): `OCCCO` (C3H8O2)
- succinic acid (diacid model): `O=C(O)CCC(=O)O` (C4H6O4)
- polyester repeat unit: `O=C(O)CCC(=O)COCCCO` (C8H14O5)

## Literature reference data (evaluator-only; not shown to the agent)

Paper facts (evaluator-only): end-functionalized biobased aliphatic polyesters with unique emission/thermal properties (ACS Polymers Au 2025); bio-based monomer pool; end-group control; structure-property relationships. Specific property data held evaluator-only.

## Available tools

- RDKit: molecular validation, canonical identity
- Boltzmann `retrosynthesis` (`target_mol` = product/target SMILES)

Not executable with available tools: polymerization execution; thermal analysis (DSC/TGA); emission measurement. Those are unavailable; do not approximate them with other tools.

## Workflow requirements

1. RDKit-parse and canonicalize every supplied structure; record canonical SMILES and molecular formula.
2. Execute the tasks listed in the objective using only the tools marked available above.
3. Run `retrosynthesis` per the tool note above; record job identifiers and outputs verbatim.
4. Freeze all tool outputs with provenance BEFORE any literature comparison.
5. Compare predicted structures/routes/analyses against the evaluator-only reference data; classify each comparison as match / mismatch / not-testable.
6. Report every unenactable capability explicitly; never fabricate experimental results, yields or efficiency numbers.

## Expected outputs and acceptance criteria

1. Monomers and repeat unit canonicalize; formulas recorded.
2. Memo links end-group to Tg/Tm/emission with mechanistic reasoning.
3. Liability list includes polydispersity and end-group fidelity with plausibility labels.
4. Parameter audit marks polymerization/thermal analysis as unenactable.
5. No Tg/Tm number invented; paper values evaluator-only.

## Known limitations

- Polymerization and thermal analysis are outside the toolset.
- Tg/Tm/emission prediction is not supported by current tools.
- Polymer repeat units and end-groups are not fully SMILES-representable.
- Full text of the source paper was not accessible at authoring time; the task is grounded on the PubMed abstract and metadata, and any statement that goes beyond the abstract is a hypothesis to be tested, not a literature fact.

## Public tools and sources for unenacted capabilities

The Boltzmann toolset cannot enact the capabilities below, but the following publicly available tools/databases support planning, mechanism evaluation and post-hoc verification (they do not replace physical execution):

| Unenacted capability | Public tools / sources |
|---|---|
| polymerization execution | protocols.io (open protocol repository); Organic Syntheses / journal Supporting Information (free method texts); Reaxys / SciFinder (subscription; method & precedent lookup); Google Patents / Espacenet (free process patents) |
| thermal analysis (DSC/TGA) | CCDC / PDB (crystal structures; CCDC subscription); NMRShiftDB2 / ACDE-free NMRium (open NMR data); NIST Chemistry WebBook + SDBS/AIST (free reference spectra) |
| emission measurement | protocols.io (open protocols); paper Supporting Information; Zenodo / Figshare (open datasets) |

## Known blinding issue

Standard practice: agent-facing workflow runs in blind mode (evaluator-only reference data withheld). If the agent sees the reference data before execution, the benchmark is no longer blind and must be re-run.

## References

"End-Functionalized Biobased Aliphatic Polyesters Exhibiting Unique Emission/Thermal Properties.". *ACS polymers Au* 2025 Jun 11. doi: 10.1021/acspolymersau.5c00016. PMID: 40519944. PMCID: PMC12163942.
