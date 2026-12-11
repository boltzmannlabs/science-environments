# Task 115 — Acyclic nucleotide analogs as CD73 inhibitors: linker-length SAR and structure-based design audit

Folder identifier: `task-115-acyclic-nucleotide-antagonist-cd73`. Use this same identifier for any matching benchmark or results artifacts.

## Paper reference

"Acyclic purine and pyrimidine nucleotide analogs as ecto-5'-nucleotidase (CD73) inhibitors.". *European journal of medicinal chemistry* 2025 Sep 15. doi: 10.1016/j.ejmech.2025.117653. PMID: 40378575. Grounded via PubMed abstract and metadata (full text not accessible at authoring time; limitation disclosed in Known limitations).

## Scientific problem and hypothesis

The authors hypothesize that acyclic purine/pyrimidine nucleotide analogs in which the ribose is replaced by an alkyl chain inhibit ecto-5'-nucleotidase (CD73) — blocking adenosine formation and the immunosuppressive tumor microenvironment — with alkyl-chain length crucial for potency, as revealed by a co-crystal structure of an N6-disubstituted acyclic ADP analog with human CD73. Hypothesis to be tested.

## Task objective

Given the structural inputs below, the agent must: (1) Enumerate the nucleotide-mimetic design elements (adenine surrogate, acyclic alkyl linker, diphosphonate phosphono group) with structure labels; (2) Map alkyl-chain length and N6-substitution (benzyl, methyl) to CD73 potency and interdomain-rotation adaptability with reasoning; (3) Enumerate design liabilities (phosphonate pharmacokinetics, selectivity over ecto-nucleotidases, solubility) with plausibility labels; (4) Assess which structure-based-design parameters are tool-representable versus unenactable. All literature values are held evaluator-only; model outputs must be reported as predictions, never as measurements.

## Input specification

| Field | Value |
|---|---|
| Task domain | Fragment-based / nucleotide-mimetic drug design |
| Source PMID | 40378575 |
| Reaction/process class | Acyclic nucleotide analogs as CD73 inhibitors: linker-length SAR and structure-based design audit |
| Reference basis | PubMed abstract + metadata |
| Blinding | structural inputs visible; all literature yields/efficiency data withheld from the agent-facing workflow |

Canonical SMILES (RDKit verified, canonicalized):

- adenine fragment: `Nc1ncnc2[nH]cnc12` (C5H5N5)
- pentyl-linker fragment: `CCCCCO` (C5H12O)
- diphosphonate fragment: `O=P(O)(O)OP(=O)(O)O` (H4O7P2)
- N6-benzyl substituent fragment: `CNc1ccccc1C` (C8H11N)

## Literature reference data (evaluator-only; not shown to the agent)

Paper facts (evaluator-only): acyclic purine/pyrimidine nucleotide analogs as CD73 inhibitors (Eur. J. Med. Chem. 2025); ribose replaced by alkyl chain; chain length crucial for potency; crystal structure of N6-disubstituted acyclic ADP analog 26 with human CD73; flexible pentyl linker adopts interdomain rotation. Specific potency data held evaluator-only.

## Available tools

- RDKit: molecular validation, canonical identity

Not executable with available tools: compound synthesis; CD73 enzymology; co-crystallography. Those are unavailable; do not approximate them with other tools.

## Workflow requirements

1. RDKit-parse and canonicalize every supplied structure; record canonical SMILES and molecular formula.
2. Execute the tasks listed in the objective using only the tools marked available above.
3. Freeze all tool outputs with provenance BEFORE any literature comparison.
4. Compare predicted structures/routes/analyses against the evaluator-only reference data; classify each comparison as match / mismatch / not-testable.
5. Report every unenactable capability explicitly; never fabricate experimental results, yields or efficiency numbers.

## Expected outputs and acceptance criteria

1. Design elements cover >=4 components with structural fragments.
2. SAR map links alkyl length and N6 substitution to potency.
3. Liability list includes phosphonate pharmacokinetics with plausibility label.
4. Parameter audit marks co-crystallography and enzymology as unenactable.
5. No potency number invented; paper values evaluator-only.

## Known limitations

- Enzymology and co-crystallography are outside the toolset.
- Protein-ligand complex structures are not SMILES-representable.
- CD73 potency prediction is not supported by current tools.
- Full text of the source paper was not accessible at authoring time; the task is grounded on the PubMed abstract and metadata, and any statement that goes beyond the abstract is a hypothesis to be tested, not a literature fact.

## Public tools and sources for unenacted capabilities

The Boltzmann toolset cannot enact the capabilities below, but the following publicly available tools/databases support planning, mechanism evaluation and post-hoc verification (they do not replace physical execution):

| Unenacted capability | Public tools / sources |
|---|---|
| compound synthesis | protocols.io (open protocol repository); Organic Syntheses / journal Supporting Information (free method texts); Google Patents / Espacenet (free process patents) |
| CD73 enzymology | journal Supporting Information / PubMed Central (open data); ChEMBL / NIST Chemistry WebBook (open compound & spectral data); protocols.io (open methods) |
| co-crystallography | journal Supporting Information / PubMed Central (open data); ChEMBL / NIST Chemistry WebBook (open compound & spectral data); protocols.io (open methods) |


## Known blinding issue

Standard practice: agent-facing workflow runs in blind mode (evaluator-only reference data withheld). If the agent sees the reference data before execution, the benchmark is no longer blind and must be re-run.

## References

"Acyclic purine and pyrimidine nucleotide analogs as ecto-5'-nucleotidase (CD73) inhibitors.". *European journal of medicinal chemistry* 2025 Sep 15. doi: 10.1016/j.ejmech.2025.117653. PMID: 40378575.
