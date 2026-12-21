# Task 31 — Potassium-base-promoted intramolecular enolate–olefin metathesis: base-dependent pathway audit

Folder identifier: `task-031-enolate-olefin-metathesis-base`. Use this same identifier for any matching benchmark or results artifacts.

## Paper reference

"A Potassium Base-Promoted Intramolecular Enolate-Olefin Metathesis.". *Chemistry (Weinheim an der Bergstrasse, Germany)* 2025 Oct 1. doi: 10.1002/chem.202500737. PMID: 40767041. PMCID: PMC12498063. Verified from PMC full text.

## Scientific problem and hypothesis

The authors hypothesize that KOtBu enables phenanthren-9-ol formation via intramolecular enolate–olefin metathesis, while KHMDS at stoichiometric loading gives good yields but catalytic KHMDS diverts to cyclobutanol. Hypothesis to be tested.

## Task objective

Given the structural inputs below, the agent must: (1) Verify canonical identities of the substrate, phenanthren-9-ol product and cyclobutanol byproduct; (2) Reason about base loading (stoichiometric vs catalytic KHMDS) and its effect on product distribution; (3) Enumerate the competing pathways (metathesis vs cyclobutanol formation) with mechanistic labels; (4) Assess which base/promoter parameters are tool-representable versus unenactable. All literature values are held evaluator-only; model outputs must be reported as predictions, never as measurements.

## Input specification

| Field | Value |
|---|---|
| Task domain | Carbocycle construction |
| Source PMID | 40767041 |
| Reaction/process class | Potassium-base-promoted intramolecular enolate–olefin metathesis: base-dependent pathway audit |
| Reference basis | PMC full text |
| Blinding | structural inputs visible; all literature yields/efficiency data withheld from the agent-facing workflow |

Canonical SMILES (RDKit verified, canonicalized):

- acyl-alkenyl biaryl substrate: `C=CCC(=O)c1ccccc1-c1ccccc1` (C16H14O)
- 9-phenanthrenol: `Oc1cc2ccccc2c2ccccc12` (C14H10O)
- cyclobutanol: `OC1CCC1` (C4H8O)

## Literature reference data (evaluator-only; not shown to the agent)

Paper facts (evaluator-only): stoichiometric KHMDS in refluxing diglyme gave good yields of phenanthren-9-ol (5a); catalytic KHMDS (20 mol%) gave cyclobutanol 2a proportionally with only trace 5a; KOtBu enabled smooth reaction. Exact yields held evaluator-only.

## Available tools

- RDKit: molecular validation, canonical identity
- Boltzmann `retrosynthesis` (`target_mol` = product/target SMILES)
- Boltzmann `forward_reaction` (`target_mol` = dot-separated reactants)

Not executable with available tools: base-promoted metathesis operation; diglyme reflux conditions; metathesis mechanism probing. Those are unavailable; do not approximate them with other tools.

## Workflow requirements

1. RDKit-parse and canonicalize every supplied structure; record canonical SMILES and molecular formula.
2. Execute the tasks listed in the objective using only the tools marked available above.
3. Run `retrosynthesis` per the tool note above; record job identifiers and outputs verbatim.
4. Run `forward_reaction` per the tool note above; record job identifiers and outputs verbatim.
5. Freeze all tool outputs with provenance BEFORE any literature comparison.
6. Compare predicted structures/routes/analyses against the evaluator-only reference data; classify each comparison as match / mismatch / not-testable.
7. Report every unenactable capability explicitly; never fabricate experimental results, yields or efficiency numbers.

## Expected outputs and acceptance criteria

1. Substrate, product and byproduct canonicalize; phenanthrenone core exact.
2. Memo distinguishes stoichiometric vs catalytic KHMDS outcomes correctly.
3. Competing-pathway list includes metathesis and cyclobutanol classes with mechanistic labels.
4. Parameter audit marks base identity/loading as unenactable.
5. No yield invented; paper values evaluator-only.

## Known limitations

- Base identity, loading and diglyme reflux are not tool-representable.
- Metathesis mechanism cannot be probed with SMILES-based tools.
- Phenanthrenone products are underrepresented; forward-prediction reliability will be low.

## Public tools and sources for unenacted capabilities

The Boltzmann toolset cannot enact the capabilities below, but the following publicly available tools/databases support planning, mechanism evaluation and post-hoc verification (they do not replace physical execution):

| Unenacted capability | Public tools / sources |
|---|---|
| base-promoted metathesis operation | protocols.io (open protocol repository); Organic Syntheses / journal Supporting Information (free method texts); Reaxys / SciFinder (subscription; method & precedent lookup); Google Patents / Espacenet (free process patents) |
| diglyme reflux conditions | protocols.io (open protocols); paper Supporting Information; Zenodo / Figshare (open datasets) |
| metathesis mechanism probing | ORCA / xtb (free quantum chemistry); RDKit + OpenMM (free molecular mechanics); protocols.io (open protocol repository); Organic Syntheses / journal Supporting Information (free method texts); Reaxys / SciFinder (subscription; method & precedent lookup); Google Patents / Espacenet (free process patents) |

## Known blinding issue

Standard practice: agent-facing workflow runs in blind mode (evaluator-only reference data withheld). If the agent sees the reference data before execution, the benchmark is no longer blind and must be re-run.

## References

"A Potassium Base-Promoted Intramolecular Enolate-Olefin Metathesis.". *Chemistry (Weinheim an der Bergstrasse, Germany)* 2025 Oct 1. doi: 10.1002/chem.202500737. PMID: 40767041. PMCID: PMC12498063.
