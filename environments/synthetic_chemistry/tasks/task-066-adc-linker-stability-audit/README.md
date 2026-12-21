# Task 66 — ADC linker stability assessment and clinical-translation audit

Folder identifier: `task-066-adc-linker-stability-audit`. Use this same identifier for any matching benchmark or results artifacts.

## Paper reference

"Re-evaluating antibody-drug conjugate linker stability: assessment, interpretation, and clinical translation.". *Annals of oncology : official journal of the European Society for Medical Oncology* 2026 Jul. doi: 10.1016/j.annonc.2026.04.008. PMID: 42025760. Grounded via PubMed abstract and metadata (full text not accessible at authoring time; limitation disclosed in Known limitations).

## Scientific problem and hypothesis

The authors (review) hypothesize that premature payload release in ADCs is not always the dominant liability; re-evaluating linker stability requires understanding the interplay of linker chemistry, plasma stability, and intracellular release kinetics. Hypothesis to be tested.

## Task objective

Given the structural inputs below, the agent must: (1) Enumerate ADC linker classes (cleavable: acid-labile, protease-cleavable, glutathione-cleavable; non-cleavable) and their stability/release trade-offs; (2) Map linker-stability failure modes (premature release vs insufficient release) to clinical consequences with plausibility labels; (3) Reason about how the review's re-evaluation framework changes the optimization target from 'maximum stability' to 'balanced release'; (4) Assess which ADC-design parameters are tool-representable versus unenactable. All literature values are held evaluator-only; model outputs must be reported as predictions, never as measurements.

## Input specification

| Field | Value |
|---|---|
| Task domain | ADC / linker chemistry |
| Source PMID | 42025760 |
| Reaction/process class | ADC linker stability assessment and clinical-translation audit |
| Reference basis | PubMed abstract + metadata |
| Blinding | structural inputs visible; all literature yields/efficiency data withheld from the agent-facing workflow |

Canonical SMILES (RDKit verified, canonicalized):

- valine-citrulline linker fragment: `CC(C)C(N)C(=O)NCC(=O)O` (C7H14N2O3)
- maleimidocaproyl fragment: `O=C(O)CCCCC1=CC(=O)NC1=O` (C9H11NO4)
- disulfide linker analog: `OCCOCSSCOCCO` (C6H14O4S2)

## Literature reference data (evaluator-only; not shown to the agent)

Review facts (evaluator-only): ADC linker stability re-evaluation (Ann. Oncol. 2026); premature release assumption questioned; linker chemistry/plasma stability/intracellular release interplay; optimization from maximum to balanced stability. Specific data held evaluator-only.

## Available tools

- RDKit: molecular validation, canonical identity
- Boltzmann `retrosynthesis` (`target_mol` = product/target SMILES)

Not executable with available tools: ADC conjugation execution; plasma stability testing; payload release assay. Those are unavailable; do not approximate them with other tools.

## Workflow requirements

1. RDKit-parse and canonicalize every supplied structure; record canonical SMILES and molecular formula.
2. Execute the tasks listed in the objective using only the tools marked available above.
3. Run `retrosynthesis` per the tool note above; record job identifiers and outputs verbatim.
4. Freeze all tool outputs with provenance BEFORE any literature comparison.
5. Compare predicted structures/routes/analyses against the evaluator-only reference data; classify each comparison as match / mismatch / not-testable.
6. Report every unenactable capability explicitly; never fabricate experimental results, yields or efficiency numbers.

## Expected outputs and acceptance criteria

1. Linker classes cover >=4 types with structural fragments canonicalized.
2. Failure-mode map links >=2 failure modes to clinical consequences.
3. Memo explains stability-vs-release balance with reasoning tied to the review.
4. Parameter audit marks ADC conjugation/testing as unenactable.
5. No stability number invented; review values evaluator-only.

## Known limitations

- ADC conjugation and stability testing are outside the toolset.
- Antibody structures are not SMILES-representable.
- Release-kinetics prediction is not supported by current tools.
- Full text of the source paper was not accessible at authoring time; the task is grounded on the PubMed abstract and metadata, and any statement that goes beyond the abstract is a hypothesis to be tested, not a literature fact.

## Public tools and sources for unenacted capabilities

The Boltzmann toolset cannot enact the capabilities below, but the following publicly available tools/databases support planning, mechanism evaluation and post-hoc verification (they do not replace physical execution):

| Unenacted capability | Public tools / sources |
|---|---|
| ADC conjugation execution | journal Supporting Information / PubMed Central (open data); ChEMBL / NIST Chemistry WebBook (open compound & spectral data); protocols.io (open methods) |
| plasma stability testing | NIST Chemistry WebBook + SDBS/AIST (free reference spectra); CCDC / PDB (structural data; CCDC subscription); Zenodo / Figshare / journal SI (open instrument data) |
| payload release assay | protocols.io (open protocol repository); ChEMBL (open bioactivity data); PDB / UniProt (open structure & sequence data); journal SI / PubMed Central (open method details) |


## Known blinding issue

Standard practice: agent-facing workflow runs in blind mode (evaluator-only reference data withheld). If the agent sees the reference data before execution, the benchmark is no longer blind and must be re-run.

## References

"Re-evaluating antibody-drug conjugate linker stability: assessment, interpretation, and clinical translation.". *Annals of oncology : official journal of the European Society for Medical Oncology* 2026 Jul. doi: 10.1016/j.annonc.2026.04.008. PMID: 42025760.
