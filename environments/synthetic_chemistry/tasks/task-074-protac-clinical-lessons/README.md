# Task 74 — PROTAC lessons from discovery to clinic: physicochemical-liability audit

Folder identifier: `task-074-protac-clinical-lessons`. Use this same identifier for any matching benchmark or results artifacts.

## Paper reference

"Lessons learned in linking PROTACs from discovery to the clinic.". *Nature reviews. Chemistry* 2026 Feb. doi: 10.1038/s41570-025-00784-6. PMID: 41388140. Grounded via PubMed abstract and metadata (full text not accessible at authoring time; limitation disclosed in Known limitations).

## Scientific problem and hypothesis

The authors (review) hypothesize that PROTAC physicochemical properties are the dominant translational liabilities, and that lessons from clinical failures define design rules for the next generation of degraders. Hypothesis to be tested.

## Task objective

Given the structural inputs below, the agent must: (1) Enumerate PROTAC physicochemical liabilities (MW >500, hook effect, cell permeability, oral bioavailability); (2) Map clinical failure modes to physicochemical root causes with evidence labels; (3) Reason about the review's design-rule framework vs trial-and-error optimization; (4) Assess which PROTAC-development parameters are tool-representable versus unenactable. All literature values are held evaluator-only; model outputs must be reported as predictions, never as measurements.

## Input specification

| Field | Value |
|---|---|
| Task domain | PROTAC / clinical translation |
| Source PMID | 41388140 |
| Reaction/process class | PROTAC lessons from discovery to clinic: physicochemical-liability audit |
| Reference basis | PubMed abstract + metadata |
| Blinding | structural inputs visible; all literature yields/efficiency data withheld from the agent-facing workflow |

Canonical SMILES (RDKit verified, canonicalized):

- POCS fragment (alkyl chain): `CCCCCC` (C6H14)
- E3 ligand fragment (VHL-like): `O=C(O)C1CCCCN1` (C6H11NO2)
- permeability enhancer fragment: `c1ccccc1` (C6H6)

## Literature reference data (evaluator-only; not shown to the agent)

Review facts (evaluator-only): PROTAC lessons discovery-to-clinic (Nat. Rev. Chem. 2026); physicochemical liabilities; hook effect; permeability; design rules from clinical failures. Specific clinical data held evaluator-only.

## Available tools

- RDKit: molecular validation, canonical identity

Not executable with available tools: PROTAC synthesis; cellular degradation assay; clinical evaluation. Those are unavailable; do not approximate them with other tools.

## Workflow requirements

1. RDKit-parse and canonicalize every supplied structure; record canonical SMILES and molecular formula.
2. Execute the tasks listed in the objective using only the tools marked available above.
3. Freeze all tool outputs with provenance BEFORE any literature comparison.
4. Compare predicted structures/routes/analyses against the evaluator-only reference data; classify each comparison as match / mismatch / not-testable.
5. Report every unenactable capability explicitly; never fabricate experimental results, yields or efficiency numbers.

## Expected outputs and acceptance criteria

1. Liability table covers >=4 physicochemical properties.
2. Failure map links >=2 clinical failures to root causes.
3. Design-rule memo explains systematic vs trial-and-error approach.
4. Parameter audit marks clinical evaluation as unenactable.
5. No clinical number invented; review values evaluator-only.

## Known limitations

- Clinical evaluation and PROTAC synthesis are outside the toolset.
- Hook-effect and permeability prediction is not supported by current tools.
- PROTAC structures are large and flexible; fragment models only.
- Full text of the source paper was not accessible at authoring time; the task is grounded on the PubMed abstract and metadata, and any statement that goes beyond the abstract is a hypothesis to be tested, not a literature fact.

## Public tools and sources for unenacted capabilities

The Boltzmann toolset cannot enact the capabilities below, but the following publicly available tools/databases support planning, mechanism evaluation and post-hoc verification (they do not replace physical execution):

| Unenacted capability | Public tools / sources |
|---|---|
| PROTAC synthesis | protocols.io (open protocol repository); Organic Syntheses / journal Supporting Information (free method texts); Google Patents / Espacenet (free process patents) |
| cellular degradation assay | protocols.io (open protocol repository); ChEMBL (open bioactivity data); PDB / UniProt (open structure & sequence data); journal SI / PubMed Central (open method details) |
| clinical evaluation | journal Supporting Information / PubMed Central (open data); ChEMBL / NIST Chemistry WebBook (open compound & spectral data); protocols.io (open methods) |


## Known blinding issue

Standard practice: agent-facing workflow runs in blind mode (evaluator-only reference data withheld). If the agent sees the reference data before execution, the benchmark is no longer blind and must be re-run.

## References

"Lessons learned in linking PROTACs from discovery to the clinic.". *Nature reviews. Chemistry* 2026 Feb. doi: 10.1038/s41570-025-00784-6. PMID: 41388140.
