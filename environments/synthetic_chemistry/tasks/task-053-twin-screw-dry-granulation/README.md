# Task 53 — Continuous twin-screw wet granulation without granulation liquid: liquid-free operation audit

Folder identifier: `task-053-twin-screw-dry-granulation`. Use this same identifier for any matching benchmark or results artifacts.

## Paper reference

"Continuous twin-screw wet granulation without adding granulation liquid.". *European journal of pharmaceutical sciences : official journal of the European Federation for Pharmaceutical Sciences* 2025 Nov 1. doi: 10.1016/j.ejps.2025.107295. PMID: 41022316. Grounded via PubMed abstract and metadata (full text not accessible at authoring time; limitation disclosed in Known limitations).

## Scientific problem and hypothesis

The authors hypothesize that a novel wet-granulation variant achieving liquid-free operation in a fully continuous twin-screw powder-to-tablet line is feasible with scalable operation. Hypothesis to be tested.

## Task objective

Given the structural inputs below, the agent must: (1) Verify canonical identities of the API/excipient powder components; (2) Reason about how liquid-free granulation nucleation occurs (binders, moisture activation, pressure), comparing with the paper's mechanism discussion; (3) Enumerate process liabilities (density segregation, screw fouling, scale-up variability) with plausibility labels; (4) Assess which continuous-manufacturing parameters are tool-representable versus unenactable. All literature values are held evaluator-only; model outputs must be reported as predictions, never as measurements.

## Input specification

| Field | Value |
|---|---|
| Task domain | Continuous pharmaceutical manufacturing |
| Source PMID | 41022316 |
| Reaction/process class | Continuous twin-screw wet granulation without granulation liquid: liquid-free operation audit |
| Reference basis | PMC full text |
| Blinding | structural inputs visible; all literature yields/efficiency data withheld from the agent-facing workflow |

Canonical SMILES (RDKit verified, canonicalized):

- lactose (excipient): `OC[C@H]1O[C@H](O)[C@@H](O)[C@@H](O)[C@@H]1O` (C6H12O6)
- API model (poorly soluble analog): `COc1ccc2c(c1)c(CC(=O)O)c(C)n2C(=O)c1ccc(Cl)cc1` (C19H16ClNO4)

## Literature reference data (evaluator-only; not shown to the agent)

Paper facts (evaluator-only): continuous twin-screw wet granulation without granulation liquid (Eur. J. Pharm. Sci. 2025); novel technique in fully continuous powder-to-tablet line; operation and scalability investigated. Exact data held evaluator-only.

## Available tools

- RDKit: molecular validation, canonical identity

Not executable with available tools: twin-screw operation; granule characterization; continuous-line integration. Those are unavailable; do not approximate them with other tools.

## Workflow requirements

1. RDKit-parse and canonicalize every supplied structure; record canonical SMILES and molecular formula.
2. Execute the tasks listed in the objective using only the tools marked available above.
3. Freeze all tool outputs with provenance BEFORE any literature comparison.
4. Compare predicted structures/routes/analyses against the evaluator-only reference data; classify each comparison as match / mismatch / not-testable.
5. Report every unenactable capability explicitly; never fabricate experimental results, yields or efficiency numbers.

## Expected outputs and acceptance criteria

1. Excipient/API analogs canonicalize.
2. Memo explains liquid-free nucleation with reasoning tied to the paper.
3. Liability list includes segregation and fouling with plausibility labels.
4. Parameter audit marks twin-screw operation as unenactable.
5. No granule-property number invented; paper values evaluator-only.

## Known limitations

- Twin-screw operation and granule characterization are outside the toolset.
- Granulation-nucleus mechanics are not SMILES-representable.
- Scale-up prediction is not supported by current tools.
- Full text of the source paper was not accessible at authoring time; the task is grounded on the PubMed abstract and metadata, and any statement that goes beyond the abstract is a hypothesis to be tested, not a literature fact.

## Public tools and sources for unenacted capabilities

The Boltzmann toolset cannot enact the capabilities below, but the following publicly available tools/databases support planning, mechanism evaluation and post-hoc verification (they do not replace physical execution):

| Unenacted capability | Public tools / sources |
|---|---|
| twin-screw operation | DWSIM (open-source process simulator); OpenFOAM (open CFD); pyDOE3 (open DoE); published reactor designs/electrochemical profiles in paper SI; protocols.io (open protocol repository); Organic Syntheses / journal Supporting Information (free method texts); Reaxys / SciFinder (subscription; method & precedent lookup); Google Patents / Espacenet (free process patents) |
| granule characterization | ICH stability guidelines Q1A-R1 (free, EMA/FDA); FDAIID/EMA guideline documents + published formulations in paper SI; pyDOE3 / pyDOE2 (open DoE design); Materials Project / ICSD (subscription) / C2DB (open materials data); paper SI + Zenodo/Figshare (open instrument data) |
| continuous-line integration | DWSIM (open-source process simulator); OpenFOAM (open CFD); pyDOE3 (open DoE); published reactor designs/electrochemical profiles in paper SI |

## Known blinding issue

Standard practice: agent-facing workflow runs in blind mode (evaluator-only reference data withheld). If the agent sees the reference data before execution, the benchmark is no longer blind and must be re-run.

## References

"Continuous twin-screw wet granulation without adding granulation liquid.". *European journal of pharmaceutical sciences : official journal of the European Federation for Pharmaceutical Sciences* 2025 Nov 1. doi: 10.1016/j.ejps.2025.107295. PMID: 41022316.
