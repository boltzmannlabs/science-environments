# Task 67 — ADC current landscape: antibody-linker-payload design-space audit

Folder identifier: `task-067-adc-payload-landscape`. Use this same identifier for any matching benchmark or results artifacts.

## Paper reference

"Antibody-drug conjugates in cancer therapy: current landscape, challenges, and future directions.". *Molecular cancer* 2025 Nov 3. doi: 10.1186/s12943-025-02489-2. PMID: 41184856. Grounded via PubMed abstract and metadata (full text not accessible at authoring time; limitation disclosed in Known limitations).

## Scientific problem and hypothesis

The authors (review) hypothesize that ADC structural components (antibody, linker, payload) jointly determine pharmacokinetics, therapeutic index and clinical performance, and that systematic design-space exploration across all three axes is needed. Hypothesis to be tested.

## Task objective

Given the structural inputs below, the agent must: (1) Enumerate ADC payload classes (auristatins, maytansinoids, calicheamicins, topoisomerase inhibitors) with mechanism labels; (2) Map how linker-payload combination affects drug-antibody ratio, stability and bystander killing; (3) Reason about the review's design-space framework vs single-component optimization; (4) Assess which ADC parameters are tool-representable versus unenactable. All literature values are held evaluator-only; model outputs must be reported as predictions, never as measurements.

## Input specification

| Field | Value |
|---|---|
| Task domain | ADC / payloads |
| Source PMID | 41184856 |
| Reaction/process class | ADC current landscape: antibody-linker-payload design-space audit |
| Reference basis | PubMed abstract + metadata |
| Blinding | structural inputs visible; all literature yields/efficiency data withheld from the agent-facing workflow |

Canonical SMILES (RDKit verified, canonicalized):

- maytansine core analog: `CCOC(=O)C(O)C(C)=Cc1cccc2oc(=O)ccc12` (C16H16O5)
- auristatin fragment: `CC(=O)N(C)CC(NC(=O)C(C)(C)C)C(=O)NCC(=O)O` (C13H23N3O5)

## Literature reference data (evaluator-only; not shown to the agent)

Review facts (evaluator-only): ADC landscape (Mol. Cancer 2025); structural components (antibodies, linkers, payloads); impact on pharmacokinetics and clinical translation; design challenges. Specific data held evaluator-only.

## Available tools

- RDKit: molecular validation, canonical identity

Not executable with available tools: ADC conjugation; clinical evaluation; pharmacokinetic testing. Those are unavailable; do not approximate them with other tools.

## Workflow requirements

1. RDKit-parse and canonicalize every supplied structure; record canonical SMILES and molecular formula.
2. Execute the tasks listed in the objective using only the tools marked available above.
3. Freeze all tool outputs with provenance BEFORE any literature comparison.
4. Compare predicted structures/routes/analyses against the evaluator-only reference data; classify each comparison as match / mismatch / not-testable.
5. Report every unenactable capability explicitly; never fabricate experimental results, yields or efficiency numbers.

## Expected outputs and acceptance criteria

1. Payload classes cover >=4 types with mechanism labels.
2. Memo links DAR to stability and bystander effect with reasoning.
3. Design-space reasoning explains multi-axis vs single-component optimization.
4. Parameter audit marks ADC execution as unenactable.
5. No performance number invented; review values evaluator-only.

## Known limitations

- ADC execution and clinical translation are outside the toolset.
- Payload structures are complex; only fragment models are representable.
- DAR/stability prediction is not supported by current tools.
- Full text of the source paper was not accessible at authoring time; the task is grounded on the PubMed abstract and metadata, and any statement that goes beyond the abstract is a hypothesis to be tested, not a literature fact.

## Public tools and sources for unenacted capabilities

The Boltzmann toolset cannot enact the capabilities below, but the following publicly available tools/databases support planning, mechanism evaluation and post-hoc verification (they do not replace physical execution):

| Unenacted capability | Public tools / sources |
|---|---|
| ADC conjugation | journal Supporting Information / PubMed Central (open data); ChEMBL / NIST Chemistry WebBook (open compound & spectral data); protocols.io (open methods) |
| clinical evaluation | journal Supporting Information / PubMed Central (open data); ChEMBL / NIST Chemistry WebBook (open compound & spectral data); protocols.io (open methods) |
| pharmacokinetic testing | journal Supporting Information / PubMed Central (open data); ChEMBL / NIST Chemistry WebBook (open compound & spectral data); protocols.io (open methods) |


## Known blinding issue

Standard practice: agent-facing workflow runs in blind mode (evaluator-only reference data withheld). If the agent sees the reference data before execution, the benchmark is no longer blind and must be re-run.

## References

"Antibody-drug conjugates in cancer therapy: current landscape, challenges, and future directions.". *Molecular cancer* 2025 Nov 3. doi: 10.1186/s12943-025-02489-2. PMID: 41184856.
