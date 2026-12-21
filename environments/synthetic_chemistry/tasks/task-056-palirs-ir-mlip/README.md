# Task 56 — Active-learning ML interatomic potential for IR spectra of catalytically relevant molecules: workflow-fit audit

Folder identifier: `task-056-palirs-ir-mlip`. Use this same identifier for any matching benchmark or results artifacts.

## Paper reference

"Leveraging active learning-enhanced machine-learned interatomic potential for efficient infrared spectra prediction.". *npj computational materials* 2025. doi: 10.1038/s41524-025-01827-8. PMID: 41181392. PMCID: PMC12571885. Verified from PMC full text.

## Scientific problem and hypothesis

The authors hypothesize that an active-learning-enhanced machine-learned interatomic potential (PALIRS) can predict IR spectra of small catalytically relevant organic molecules at far lower cost than DFT-based ab-initio MD, without sacrificing interpretability of reaction intermediates. Hypothesis to be tested.

## Task objective

Given the structural inputs below, the agent must: (1) Verify canonical identities of a small catalytically relevant organic molecule test set (e.g. formic acid, formaldehyde, methanol); (2) Trace the PALIRS workflow (active learning loop, MLIP training, IR spectrum prediction) and compare with the paper's pipeline; (3) Enumerate computational-cost vs accuracy trade-offs and the active-learning data-acquisition criterion with plausibility labels; (4) Assess which spectroscopy/ML workflow steps are tool-representable versus unenactable. All literature values are held evaluator-only; model outputs must be reported as predictions, never as measurements.

## Input specification

| Field | Value |
|---|---|
| Task domain | Computational spectroscopy / ML |
| Source PMID | 41181392 |
| Reaction/process class | Active-learning ML interatomic potential for IR spectra of catalytically relevant molecules: workflow-fit audit |
| Reference basis | PMC full text |
| Blinding | structural inputs visible; all literature yields/efficiency data withheld from the agent-facing workflow |

Canonical SMILES (RDKit verified, canonicalized):

- formic acid: `O=CO` (CH2O2)
- formaldehyde: `C=O` (CH2O)
- methanol: `CO` (CH4O)
- acetic acid: `CC(=O)O` (C2H4O2)

## Literature reference data (evaluator-only; not shown to the agent)

Paper facts (evaluator-only): PALIRS open-source framework (npj Comput. Mater. 2025); active learning to train MLIPs for IR spectra of small catalytically relevant organics; replaces expensive DFT-based AIMD; in-situ reaction-intermediate observation. Accuracy/cost data held evaluator-only.

## Available tools

- RDKit: molecular validation, canonical identity

Not executable with available tools: MLIP training; IR spectrum simulation; active-learning loop execution. Those are unavailable; do not approximate them with other tools.

## Workflow requirements

1. RDKit-parse and canonicalize every supplied structure; record canonical SMILES and molecular formula.
2. Execute the tasks listed in the objective using only the tools marked available above.
3. Freeze all tool outputs with provenance BEFORE any literature comparison.
4. Compare predicted structures/routes/analyses against the evaluator-only reference data; classify each comparison as match / mismatch / not-testable.
5. Report every unenactable capability explicitly; never fabricate experimental results, yields or efficiency numbers.

## Expected outputs and acceptance criteria

1. Test-set molecules canonicalize.
2. Workflow memo covers active learning, MLIP training and IR prediction steps in order.
3. Trade-off list addresses cost-vs-accuracy and acquisition criterion with plausibility labels.
4. Parameter audit marks MLIP training/IR simulation as unenactable.
5. No accuracy number invented; paper values evaluator-only.

## Known limitations

- MLIP training and IR spectrum simulation are outside the toolset.
- Vibrational frequencies are not SMILES-representable outputs.
- Active-learning data acquisition cannot be executed here.

## Public tools and sources for unenacted capabilities

The Boltzmann toolset cannot enact the capabilities below, but the following publicly available tools/databases support planning, mechanism evaluation and post-hoc verification (they do not replace physical execution):

| Unenacted capability | Public tools / sources |
|---|---|
| MLIP training | PALIRS (open-source, the source paper's own package); MACE / CHGNet / ORCA-ML (open MLIPs); ASE (Atomic Simulation Environment, free) |
| IR spectrum simulation | PALIRS (open-source, the source paper's own package); MACE / CHGNet / ORCA-ML (open MLIPs); ASE (Atomic Simulation Environment, free) |
| active-learning loop execution | PALIRS (open-source, the source paper's own package); MACE / CHGNet / ORCA-ML (open MLIPs); ASE (Atomic Simulation Environment, free); protocols.io (open protocol repository); Organic Syntheses / journal Supporting Information (free method texts); Reaxys / SciFinder (subscription; method & precedent lookup); Google Patents / Espacenet (free process patents) |

## Known blinding issue

Standard practice: agent-facing workflow runs in blind mode (evaluator-only reference data withheld). If the agent sees the reference data before execution, the benchmark is no longer blind and must be re-run.

## References

"Leveraging active learning-enhanced machine-learned interatomic potential for efficient infrared spectra prediction.". *npj computational materials* 2025. doi: 10.1038/s41524-025-01827-8. PMID: 41181392. PMCID: PMC12571885.
