# Task 58 — Denaturation-dependent separation of circular vs linear RNA: method-mechanism audit

Folder identifier: `task-058-circRNA-denaturation-separation`. Use this same identifier for any matching benchmark or results artifacts.

## Paper reference

"RNA denaturation underlies circular RNA separation.". *Nucleic acids research* 2025 Nov 13. doi: 10.1093/nar/gkaf1160. PMID: 41261866. PMCID: PMC12630139. Grounded via PubMed abstract and metadata (full text not accessible at authoring time; limitation disclosed in Known limitations).

## Scientific problem and hypothesis

The authors hypothesize that gel electrophoresis and HPLC-SEC separate circRNAs from linear byproducts through denaturation-dependent structural effects, with the synthesis strategy (ligase vs ribozyme) dictating purification complexity. Hypothesis to be tested.

## Task objective

Given the structural inputs below, the agent must: (1) Document circular RNA topology (covalently closed, no free ends) versus linear RNA byproducts; (2) Trace how denaturation changes circRNA/linear-RNA electrophoretic and SEC behavior, comparing with the paper's systematic evaluation; (3) Enumerate purification liabilities (byproduct co-elution, denaturant compatibility, topological isoforms) with plausibility labels; (4) Assess which RNA-analytics parameters are tool-representable versus unenactable. All literature values are held evaluator-only; model outputs must be reported as predictions, never as measurements.

## Input specification

| Field | Value |
|---|---|
| Task domain | RNA analytics / separation |
| Source PMID | 41261866 |
| Reaction/process class | Denaturation-dependent separation of circular vs linear RNA: method-mechanism audit |
| Reference basis | PubMed abstract + metadata |
| Blinding | structural inputs visible; all literature yields/efficiency data withheld from the agent-facing workflow |

Canonical SMILES (RDKit verified, canonicalized):

- linear RNA fragment model (nucleoside analog): `NC(=O)Nc1ncnc2ncn([C@H]3O[C@H](CO)[C@@H](O)[C@@H]3O)c12` (C11H14N6O5)
- urea (denaturant analog): `NC(N)=O` (CH4N2O)

## Literature reference data (evaluator-only; not shown to the agent)

Paper facts (evaluator-only): RNA denaturation underlies circRNA separation (Nucleic Acids Res. 2025); systematic evaluation of gel electrophoresis and HPLC-SEC; ligase- vs ribozyme-based synthesis dictates purification complexity; improved stability/immunogenicity of circRNA therapeutics. Exact separation data held evaluator-only.

## Available tools

- RDKit: molecular validation, canonical identity

Not executable with available tools: gel electrophoresis execution; HPLC-SEC operation; RNA denaturation profiling. Those are unavailable; do not approximate them with other tools.

## Workflow requirements

1. RDKit-parse and canonicalize every supplied structure; record canonical SMILES and molecular formula.
2. Execute the tasks listed in the objective using only the tools marked available above.
3. Freeze all tool outputs with provenance BEFORE any literature comparison.
4. Compare predicted structures/routes/analyses against the evaluator-only reference data; classify each comparison as match / mismatch / not-testable.
5. Report every unenactable capability explicitly; never fabricate experimental results, yields or efficiency numbers.

## Expected outputs and acceptance criteria

1. Topology documentation distinguishes closed circular vs linear ends correctly.
2. Memo explains denaturation-dependent separation with reasoning tied to the paper.
3. Liability list includes co-elution and topological isoforms with plausibility labels.
4. Parameter audit marks electrophoresis/HPLC execution as unenactable.
5. No resolution number invented; paper values evaluator-only.

## Known limitations

- RNA secondary/tertiary structure is not SMILES-representable.
- Gel electrophoresis and HPLC-SEC execution are outside the toolset.
- Topology-dependent separation prediction is not supported by current tools.
- Full text of the source paper was not accessible at authoring time; the task is grounded on the PubMed abstract and metadata, and any statement that goes beyond the abstract is a hypothesis to be tested, not a literature fact.

## Public tools and sources for unenacted capabilities

The Boltzmann toolset cannot enact the capabilities below, but the following publicly available tools/databases support planning, mechanism evaluation and post-hoc verification (they do not replace physical execution):

| Unenacted capability | Public tools / sources |
|---|---|
| gel electrophoresis execution | ChEMBL / PubChem BioAssay / BindingDB (activity data); BRENDA (enzyme kinetics); PDB / AlphaFold DB (structures); RNAcentral (RNA sequences); protocols.io (open protocol repository); Organic Syntheses / journal Supporting Information (free method texts); Reaxys / SciFinder (subscription; method & precedent lookup); Google Patents / Espacenet (free process patents) |
| HPLC-SEC operation | MoMA (open-source retention-model prediction); METLIN / GNPS / MetaboLights (open MS/MS + metabolomics data); published chiral HPLC/SFC methods in paper SI; protocols.io (open protocol repository); Organic Syntheses / journal Supporting Information (free method texts); Reaxys / SciFinder (subscription; method & precedent lookup); Google Patents / Espacenet (free process patents) |
| RNA denaturation profiling | ChEMBL / PubChem BioAssay / BindingDB (activity data); BRENDA (enzyme kinetics); PDB / AlphaFold DB (structures); RNAcentral (RNA sequences) |

## Known blinding issue

Standard practice: agent-facing workflow runs in blind mode (evaluator-only reference data withheld). If the agent sees the reference data before execution, the benchmark is no longer blind and must be re-run.

## References

"RNA denaturation underlies circular RNA separation.". *Nucleic acids research* 2025 Nov 13. doi: 10.1093/nar/gkaf1160. PMID: 41261866. PMCID: PMC12630139.
