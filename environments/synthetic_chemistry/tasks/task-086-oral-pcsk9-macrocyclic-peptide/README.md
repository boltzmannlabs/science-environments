# Task 86 — Oral macrocyclic peptide PCSK9 inhibitor (MK-0616): oral-bioavailability design audit

Folder identifier: `task-086-oral-pcsk9-macrocyclic-peptide`. Use this same identifier for any matching benchmark or results artifacts.

## Paper reference

"New Oral PCSK9 Inhibitor: "MK-0616".". *Cardiology in review* 2025 Nov-Dec 01. doi: 10.1097/CRD.0000000000000655. PMID: 38285643. Grounded via PubMed abstract and metadata (full text not accessible at authoring time; limitation disclosed in Known limitations).

## Scientific problem and hypothesis

The authors (review) hypothesize that the oral macrocyclic peptide inhibitor MK-0616 achieves oral bioavailability against injectable monoclonal antibodies and siRNA PCSK9 inhibitors through macrocyclic constraint and permeability-enabling design, representing a patient-friendly alternative for hypercholesterolemia. Hypothesis to be tested.

## Task objective

Given the structural inputs below, the agent must: (1) Enumerate the macrocyclic peptide design elements for oral bioavailability (macrocyclization, N-methylation, permeability); (2) Map design elements to oral-bioavailability outcomes, comparing with injectable mAb/siRNA PCSK9 inhibitors; (3) Enumerate design liabilities (membrane permeability, metabolic stability, target engagement) with plausibility labels; (4) Assess which peptide-therapeutic parameters are tool-representable versus unenactable. All literature values are held evaluator-only; model outputs must be reported as predictions, never as measurements.

## Input specification

| Field | Value |
|---|---|
| Task domain | Peptide therapeutics / macrocyclization |
| Source PMID | 38285643 |
| Reaction/process class | Oral macrocyclic peptide PCSK9 inhibitor (MK-0616): oral-bioavailability design audit |
| Reference basis | PubMed abstract + metadata |
| Blinding | structural inputs visible; all literature yields/efficiency data withheld from the agent-facing workflow |

Canonical SMILES (RDKit verified, canonicalized):

- macrocycle fragment analog: `O=C1CCCCN1` (C5H9NO)
- N-methyl amide fragment: `CNC(C)=O` (C3H7NO)
- permeability enhancer fragment: `c1ccccc1` (C6H6)

## Literature reference data (evaluator-only; not shown to the agent)

Review facts (evaluator-only): oral macrocyclic peptide PCSK9 inhibitor MK-0616 (Cardiol. Rev. 2025); oral vs injectable mAb/siRNA PCSK9 inhibitors; hypercholesterolemia treatment; macrocyclic constraint for bioavailability. Specific bioavailability data held evaluator-only.

## Available tools

- RDKit: molecular validation, canonical identity

Not executable with available tools: peptide synthesis; bioavailability testing; PCSK9 binding assay. Those are unavailable; do not approximate them with other tools.

## Workflow requirements

1. RDKit-parse and canonicalize every supplied structure; record canonical SMILES and molecular formula.
2. Execute the tasks listed in the objective using only the tools marked available above.
3. Freeze all tool outputs with provenance BEFORE any literature comparison.
4. Compare predicted structures/routes/analyses against the evaluator-only reference data; classify each comparison as match / mismatch / not-testable.
5. Report every unenactable capability explicitly; never fabricate experimental results, yields or efficiency numbers.

## Expected outputs and acceptance criteria

1. Design elements cover >=3 components with structural fragments.
2. Bioavailability map links design to oral delivery vs injectables.
3. Liability list includes membrane permeability with plausibility label.
4. Parameter audit marks peptide synthesis as unenactable.
5. No bioavailability number invented; review values evaluator-only.

## Known limitations

- Peptide synthesis and bioavailability testing are outside the toolset.
- Macrocyclic peptide structures are not fully SMILES-representable.
- Oral bioavailability prediction is not supported by current tools.
- Full text of the source paper was not accessible at authoring time; the task is grounded on the PubMed abstract and metadata, and any statement that goes beyond the abstract is a hypothesis to be tested, not a literature fact.

## Public tools and sources for unenacted capabilities

The Boltzmann toolset cannot enact the capabilities below, but the following publicly available tools/databases support planning, mechanism evaluation and post-hoc verification (they do not replace physical execution):

| Unenacted capability | Public tools / sources |
|---|---|
| peptide synthesis | protocols.io (open protocol repository); Organic Syntheses / journal Supporting Information (free method texts); Google Patents / Espacenet (free process patents); protocols.io (open protocol repository); ChEMBL (open bioactivity data); PDB / UniProt (open structure & sequence data); journal SI / PubMed Central (open method details) |
| bioavailability testing | journal Supporting Information / PubMed Central (open data); ChEMBL / NIST Chemistry WebBook (open compound & spectral data); protocols.io (open methods) |
| PCSK9 binding assay | NIST Chemistry WebBook + SDBS/AIST (free reference spectra); CCDC / PDB (structural data; CCDC subscription); Zenodo / Figshare / journal SI (open instrument data); protocols.io (open protocol repository); ChEMBL (open bioactivity data); PDB / UniProt (open structure & sequence data); journal SI / PubMed Central (open method details) |


## Known blinding issue

Standard practice: agent-facing workflow runs in blind mode (evaluator-only reference data withheld). If the agent sees the reference data before execution, the benchmark is no longer blind and must be re-run.

## References

"New Oral PCSK9 Inhibitor: "MK-0616".". *Cardiology in review* 2025 Nov-Dec 01. doi: 10.1097/CRD.0000000000000655. PMID: 38285643.
