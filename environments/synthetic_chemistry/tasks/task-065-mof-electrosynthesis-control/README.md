# Task 65 — Electrochemical MOF electrosynthesis mechanisms and electrical control: parameter-mechanism audit

Folder identifier: `task-065-mof-electrosynthesis-control`. Use this same identifier for any matching benchmark or results artifacts.

## Paper reference

"Controlled Electrosynthesis of Metal-Organic Frameworks.". *The journal of physical chemistry letters* 2026 Aug 20. doi: 10.1021/acs.jpclett.6c01805. PMID: 42622470. Grounded via PubMed abstract and metadata (full text not accessible at authoring time; limitation disclosed in Known limitations).

## Scientific problem and hypothesis

The authors (review) hypothesize that electrochemical MOF synthesis (anodic dissolution, metal-ion oxidation/reduction, ligand oxidation, reductive deprotonation) enables decoupled control of nucleation and growth via applied potential, giving precise crystallinity/phase/thickness control at room temperature. Hypothesis to be tested.

## Task objective

Given the structural inputs below, the agent must: (1) Verify canonical identities of the MOF metal-node analog, the linker and the electrolyte; document MOF topology as non-SMILES; (2) Map the five electrosynthesis mechanisms in the perspective to the electrical parameter each exploits, labeling fit as hypothesis; (3) Enumerate MOF-electrosynthesis liabilities (phase ambiguity, film quality, conductivity) with plausibility labels; (4) Assess which MOF-electrochemistry parameters are tool-representable versus unenactable. All literature values are held evaluator-only; model outputs must be reported as predictions, never as measurements.

## Input specification

| Field | Value |
|---|---|
| Task domain | Electrochemical MOF synthesis |
| Source PMID | 42622470 |
| Reaction/process class | Electrochemical MOF electrosynthesis mechanisms and electrical control: parameter-mechanism audit |
| Reference basis | PubMed abstract + metadata |
| Blinding | structural inputs visible; all literature yields/efficiency data withheld from the agent-facing workflow |

Canonical SMILES (RDKit verified, canonicalized):

- terephthalic acid (BDC analog): `O=C(O)c1ccc(C(=O)O)cc1` (C8H6O4)
- zinc carboxylate node fragment: `O=C(O)c1ccccc1.[Zn+2]` (C7H6O2Zn+2)
- supporting electrolyte analog: `CCCC[N+](CCCC)(CCCC)CCCC.F[B-](F)(F)F` (C16H36BF4N)

## Literature reference data (evaluator-only; not shown to the agent)

Perspective facts (evaluator-only): controlled electrosynthesis of MOFs (J. Phys. Chem. Lett. 2025); mechanisms (anodic dissolution, metal-ion oxidation/reduction, ligand oxidation, reductive deprotonation); electrical decoupling of nucleation/growth; room-temperature operation; applications in gas separation, catalysis, sensing. Potential/crystallinity data held evaluator-only.

## Available tools

- RDKit: molecular validation, canonical identity
- Boltzmann `retrosynthesis` (`target_mol` = product/target SMILES)

Not executable with available tools: MOF electrosynthesis execution; crystallinity/phase characterization; potential control. Those are unavailable; do not approximate them with other tools.

## Workflow requirements

1. RDKit-parse and canonicalize every supplied structure; record canonical SMILES and molecular formula.
2. Execute the tasks listed in the objective using only the tools marked available above.
3. Run `retrosynthesis` per the tool note above; record job identifiers and outputs verbatim.
4. Freeze all tool outputs with provenance BEFORE any literature comparison.
5. Compare predicted structures/routes/analyses against the evaluator-only reference data; classify each comparison as match / mismatch / not-testable.
6. Report every unenactable capability explicitly; never fabricate experimental results, yields or efficiency numbers.

## Expected outputs and acceptance criteria

1. Linker and metal-node analog canonicalize; MOF framework documented as non-SMILES.
2. Mechanism map covers all five electrosynthesis mechanisms with their electrical levers.
3. Liability list includes phase ambiguity and film quality with plausibility labels.
4. Parameter audit marks MOF electrosynthesis execution as unenactable.
5. No crystallinity number invented; review values evaluator-only.

## Known limitations

- MOF framework topologies are not SMILES-representable.
- Electrochemical MOF growth and crystallinity control are outside the toolset.
- Phase-selectivity prediction is not supported by current tools.
- Full text of the source paper was not accessible at authoring time; the task is grounded on the PubMed abstract and metadata, and any statement that goes beyond the abstract is a hypothesis to be tested, not a literature fact.

## Public tools and sources for unenacted capabilities

The Boltzmann toolset cannot enact the capabilities below, but the following publicly available tools/databases support planning, mechanism evaluation and post-hoc verification (they do not replace physical execution):

| Unenacted capability | Public tools / sources |
|---|---|
| MOF electrosynthesis execution | DWSIM (open-source process simulator); OpenFOAM (open CFD); pyDOE3 (open DoE); published reactor designs/electrochemical profiles in paper SI; protocols.io (open protocol repository); Organic Syntheses / journal Supporting Information (free method texts); Reaxys / SciFinder (subscription; method & precedent lookup); Google Patents / Espacenet (free process patents) |
| crystallinity/phase characterization | Materials Project / ICSD (subscription) / C2DB (open materials data); paper SI + Zenodo/Figshare (open instrument data) |
| potential control | DWSIM (open-source process simulator); OpenFOAM (open CFD); pyDOE3 (open DoE); published reactor designs/electrochemical profiles in paper SI |

## Known blinding issue

Standard practice: agent-facing workflow runs in blind mode (evaluator-only reference data withheld). If the agent sees the reference data before execution, the benchmark is no longer blind and must be re-run.

## References

"Controlled Electrosynthesis of Metal-Organic Frameworks.". *The journal of physical chemistry letters* 2026 Aug 20. doi: 10.1021/acs.jpclett.6c01805. PMID: 42622470.
