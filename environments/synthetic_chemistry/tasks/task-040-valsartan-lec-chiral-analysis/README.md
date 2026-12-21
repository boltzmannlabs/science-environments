# Task 40 — Ligand-exchange chromatography for valsartan chiral analysis on a non-chiral column: method-fit audit

Folder identifier: `task-040-valsartan-lec-chiral-analysis`. Use this same identifier for any matching benchmark or results artifacts.

## Paper reference

"Revisiting ligand-exchange chromatography for valsartan chiral analysis using a conventional non-chiral column.". *Journal of pharmaceutical sciences* 2025 Jul. doi: 10.1016/j.xphs.2025.103797. PMID: 40320241. Grounded via PubMed abstract and metadata (full text not accessible at authoring time; limitation disclosed in Known limitations).

## Scientific problem and hypothesis

The authors hypothesize that ligand-exchange chromatography (LEC) on a conventional non-chiral column can achieve valsartan chiral analysis cost-effectively, replacing expensive chiral columns. Hypothesis to be tested.

## Task objective

Given the structural inputs below, the agent must: (1) Verify canonical identity of valsartan and its stereocenter(s); (2) Compare LEC and chiral-column HPLC for valsartan chiral resolution using the paper's method-fit criteria; (3) Enumerate LEC method parameters (metal counterion, mobile-phase composition, temperature) affecting resolution with plausibility labels; (4) Assess which chromatographic parameters are tool-representable versus unenactable. All literature values are held evaluator-only; model outputs must be reported as predictions, never as measurements.

## Input specification

| Field | Value |
|---|---|
| Task domain | Analytical / chiral chromatography |
| Source PMID | 40320241 |
| Reaction/process class | Ligand-exchange chromatography for valsartan chiral analysis on a non-chiral column: method-fit audit |
| Reference basis | PubMed abstract + metadata |
| Blinding | structural inputs visible; all literature yields/efficiency data withheld from the agent-facing workflow |

Canonical SMILES (RDKit verified, canonicalized):

- valsartan: `CCCCC(=O)N(Cc1ccc(-c2ccccc2-c2nn[nH]n2)cc1)[C@@H](CC)C(=O)O` (C23H27N5O3)
- valsartan (R-enantiomer model): `CCCCC(=O)N(Cc1ccc(-c2ccccc2-c2nn[nH]n2)cc1)[C@H](CC)C(=O)O` (C23H27N5O3)

## Literature reference data (evaluator-only; not shown to the agent)

Paper facts (evaluator-only): LEC for valsartan chiral analysis on conventional non-chiral column (J. Pharm. Sci. 2025); cost-effective alternative to chiral columns; method parameters explored. Specific resolution data held evaluator-only.

## Available tools

- RDKit: molecular validation, canonical identity

Not executable with available tools: LEC execution; chiral resolution measurement; chromatographic method development. Those are unavailable; do not approximate them with other tools.

## Workflow requirements

1. RDKit-parse and canonicalize every supplied structure; record canonical SMILES and molecular formula.
2. Execute the tasks listed in the objective using only the tools marked available above.
3. Freeze all tool outputs with provenance BEFORE any literature comparison.
4. Compare predicted structures/routes/analyses against the evaluator-only reference data; classify each comparison as match / mismatch / not-testable.
5. Report every unenactable capability explicitly; never fabricate experimental results, yields or efficiency numbers.

## Expected outputs and acceptance criteria

1. Valsartan canonicalizes; stereocenter documented.
2. Memo contrasts LEC vs chiral-column HPLC on cost/resolution.
3. Parameter list includes metal counterion, mobile phase, temperature with plausibility labels.
4. Parameter audit marks chromatography execution as unenactable.
5. No resolution number invented; paper values evaluator-only.

## Known limitations

- Chromatographic execution and resolution measurement are outside the toolset.
- Chiral resolution prediction is not supported by current tools.
- LEC metal-counterion chemistry is not SMILES-representable.
- Full text of the source paper was not accessible at authoring time; the task is grounded on the PubMed abstract and metadata, and any statement that goes beyond the abstract is a hypothesis to be tested, not a literature fact.

## Public tools and sources for unenacted capabilities

The Boltzmann toolset cannot enact the capabilities below, but the following publicly available tools/databases support planning, mechanism evaluation and post-hoc verification (they do not replace physical execution):

| Unenacted capability | Public tools / sources |
|---|---|
| LEC execution | MoMA (open-source retention-model prediction); METLIN / GNPS / MetaboLights (open MS/MS + metabolomics data); published chiral HPLC/SFC methods in paper SI; protocols.io (open protocol repository); Organic Syntheses / journal Supporting Information (free method texts); Reaxys / SciFinder (subscription; method & precedent lookup); Google Patents / Espacenet (free process patents) |
| chiral resolution measurement | MoMA (open-source retention-model prediction); METLIN / GNPS / MetaboLights (open MS/MS + metabolomics data); published chiral HPLC/SFC methods in paper SI |
| chromatographic method development | MoMA (open-source retention-model prediction); METLIN / GNPS / MetaboLights (open MS/MS + metabolomics data); published chiral HPLC/SFC methods in paper SI |

## Known blinding issue

Standard practice: agent-facing workflow runs in blind mode (evaluator-only reference data withheld). If the agent sees the reference data before execution, the benchmark is no longer blind and must be re-run.

## References

"Revisiting ligand-exchange chromatography for valsartan chiral analysis using a conventional non-chiral column.". *Journal of pharmaceutical sciences* 2025 Jul. doi: 10.1016/j.xphs.2025.103797. PMID: 40320241.
