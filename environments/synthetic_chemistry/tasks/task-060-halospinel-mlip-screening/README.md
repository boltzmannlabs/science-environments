# Task 60 — Cation-ordered Li halospinel solid electrolytes via UMLIP+DFT screening: cost-mitigation audit

Folder identifier: `task-060-halospinel-mlip-screening`. Use this same identifier for any matching benchmark or results artifacts.

## Paper reference

"Cation-Ordering-Driven Design of Superionic Lithium Halospinels.". *Journal of the American Chemical Society* 2026 Jan 14. doi: 10.1021/jacs.5c15656. PMID: 41453055. Grounded via PubMed abstract and metadata (full text not accessible at authoring time; limitation disclosed in Known limitations).

## Scientific problem and hypothesis

The authors hypothesize that Mg2+/Al3+/Zr4+-substituted Li2Sc2/3Cl4 halospinels predicted by universal ML interatomic potentials (M3GNET) plus DFT retain superionic conductivity at lower cost than the Sc-containing parent (1.5 mS/cm, stable to 4.6 V). Hypothesis to be tested.

## Task objective

Given the structural inputs below, the agent must: (1) Document the halospinel Li2Sc2/3Cl4 structure and its Sc-content cost liability (non-SMILES; documented); (2) Trace the screening workflow (UMLIP pre-screen, DFT refinement, cation-ordering criterion) and compare with the paper's pipeline; (3) Enumerate design liabilities (conductivity loss on substitution, phase instability, synthesis difficulty) with plausibility labels; (4) Assess which solid-state-electrolyte design parameters are tool-representable versus unenactable. All literature values are held evaluator-only; model outputs must be reported as predictions, never as measurements.

## Input specification

| Field | Value |
|---|---|
| Task domain | Solid electrolytes / computational screening |
| Source PMID | 41453055 |
| Reaction/process class | Cation-ordered Li halospinel solid electrolytes via UMLIP+DFT screening: cost-mitigation audit |
| Reference basis | PubMed abstract + metadata |
| Blinding | structural inputs visible; all literature yields/efficiency data withheld from the agent-facing workflow |

Canonical SMILES (RDKit verified, canonicalized):

- LiTFSI electrolyte salt analog: `O=S(=O)([O-])N(C(F)(F)F)S(=O)(=O)C(F)(F)F.[Li+]` (C2F6LiNO5S2)

## Literature reference data (evaluator-only; not shown to the agent)

Paper facts (evaluator-only): cation-ordering-driven design of superionic Li halospinels (JACS 2025); Li2Sc2/3Cl4 parent 1.5 mS/cm, 4.6 V stability; M3GNET UMLIP + DFT screening of Mg/Al/Zr substitutions; cost mitigation for ASSBs. Screening data held evaluator-only.

## Available tools

- RDKit: molecular validation, canonical identity

Not executable with available tools: UMLIP/DFT screening; solid-state electrolyte synthesis; ionic conductivity measurement. Those are unavailable; do not approximate them with other tools.

## Workflow requirements

1. RDKit-parse and canonicalize every supplied structure; record canonical SMILES and molecular formula.
2. Execute the tasks listed in the objective using only the tools marked available above.
3. Freeze all tool outputs with provenance BEFORE any literature comparison.
4. Compare predicted structures/routes/analyses against the evaluator-only reference data; classify each comparison as match / mismatch / not-testable.
5. Report every unenactable capability explicitly; never fabricate experimental results, yields or efficiency numbers.

## Expected outputs and acceptance criteria

1. Halospinel composition and substitution set documented precisely.
2. Workflow memo covers UMLIP pre-screen, DFT refinement and cation ordering in order.
3. Liability list includes conductivity loss and phase instability with plausibility labels.
4. Parameter audit marks UMLIP/DFT execution as unenactable.
5. No conductivity number invented; paper values evaluator-only.

## Known limitations

- Inorganic halospinel structures are not SMILES-representable.
- UMLIP/DFT screening and solid-state synthesis are outside the toolset.
- Ionic-conductivity prediction is not supported by current tools.
- Full text of the source paper was not accessible at authoring time; the task is grounded on the PubMed abstract and metadata, and any statement that goes beyond the abstract is a hypothesis to be tested, not a literature fact.

## Public tools and sources for unenacted capabilities

The Boltzmann toolset cannot enact the capabilities below, but the following publicly available tools/databases support planning, mechanism evaluation and post-hoc verification (they do not replace physical execution):

| Unenacted capability | Public tools / sources |
|---|---|
| UMLIP/DFT screening | PALIRS (open-source, the source paper's own package); MACE / CHGNet / ORCA-ML (open MLIPs); ASE (Atomic Simulation Environment, free); ORCA (free DFT); xtb / GFN2-xTB (free semiempirical); Materials Project / OQMD / AFLOW (open DFT databases) |
| solid-state electrolyte synthesis | Materials Project / ICSD (subscription) / C2DB (open materials data); paper SI + Zenodo/Figshare (open instrument data); protocols.io (open protocol repository); Organic Syntheses / journal Supporting Information (free method texts); Reaxys / SciFinder (subscription; method & precedent lookup); Google Patents / Espacenet (free process patents) |
| ionic conductivity measurement | Materials Project / ICSD (subscription) / C2DB (open materials data); paper SI + Zenodo/Figshare (open instrument data) |

## Known blinding issue

Standard practice: agent-facing workflow runs in blind mode (evaluator-only reference data withheld). If the agent sees the reference data before execution, the benchmark is no longer blind and must be re-run.

## References

"Cation-Ordering-Driven Design of Superionic Lithium Halospinels.". *Journal of the American Chemical Society* 2026 Jan 14. doi: 10.1021/jacs.5c15656. PMID: 41453055.
