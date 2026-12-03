# Monoclonal Antibody Design Models and Tools

This guide describes model and tool capabilities for monoclonal antibody design, optimization and evaluation.

Select methods according to the scientific question, target context, antibody format, available inputs and evaluation objective. The capabilities below support de novo monoclonal discovery and reference-guided optimization.

Task-specific methods, settings and outcomes are recorded in the task, configuration, run and result folders. See [STATUS.md](STATUS.md) for current scientific coverage.

## Capability Areas

| Capability | Intended role | Expected evidence |
| --- | --- | --- |
| Target and reference review | Establish sequence identity, construct boundaries, structural provenance and relevant biological context. | Verified input records, chain and residue mappings, missing regions and preparation history. |
| Antibody annotation | Identify domains, chain pairing, framework regions and CDR boundaries under a declared numbering scheme. | Consistent annotations and an explicit record of permitted and protected positions. |
| Candidate generation | Propose candidates within the selected design mode, molecular format and editing constraints. | Complete candidate representations, unique identifiers and traceable sequence origins or reference changes. |
| Structure assessment | Evaluate antibody folding and antibody–target complexes. | Structural models, confidence and geometry measurements, assessed regions and uncertainty. |
| Interface assessment | Examine binding-region compatibility, contacts, clashes and applicable interaction scores. | Candidate-level measurements with target context, definitions and matched reference comparisons. |
| Property assessment | Assess applicable stability, solubility, aggregation, expression, humanness and other sequence or structural liabilities. | Separate property estimates, method applicability and evaluation scope for the evaluated format. |
| Specificity assessment | Compare evidence for intended recognition and relevant alternative targets or binding regions. | Defined comparison panels, controls and the scope of any selectivity conclusion. |
| Chain and domain compatibility | Evaluate heavy/light-chain pairing, domain organization and structural compatibility for the selected antibody format. | Chain identities, pairing checks and format-specific structural findings. |
| Benchmarking and reporting | Compare eligible results, retain uncertainty and produce reproducible summaries. | Metric definitions, benchmark scope, candidate/reference comparisons and supporting artifacts. |

These capabilities describe the intended tool roles. A single model need not cover every role, and a workflow should include only stages justified by the task.

## Representative Use Cases

| Use case | Starting information | Selection and evaluation priorities |
| --- | --- | --- |
| De novo monoclonal design | Target sequence or structure, design objective and any allowed framework or scaffold. | Methods applicable to the available target context and antibody format; explicit candidate origins and independent evaluation. |
| Reference-antibody optimization | Verified paired reference, target context and permitted edits. | Constraint-aware changes and matched reference/candidate assessment of the requested objective. |
| Epitope-directed design | A defined target construct and mapped binding region. | Methods that can represent the supplied epitope constraints and assess accessibility in the relevant target context. |
| Framework-guided CDR design | Complete framework sequences, CDR boundaries and allowed loop changes. | Preservation of protected residues, chain pairing and the declared antibody representation. |
| Humanization | A supplied antibody, humanness objective and properties to retain. | Sequence assessment alongside structural, interaction and developability evidence; humanness scores alone do not establish reduced immunogenicity. |
| Developability optimization | A candidate or reference with identified property concerns. | Methods relevant to the specific liability and format, with explicit trade-offs against binding and structural requirements. |
| Glycan-aware interface assessment | Target modification context, structural mapping and a reference or candidate complex. | Preservation of the declared target context and explicit assumptions when assessing accessibility and interface compatibility. |
| Reconstruction benchmarking | A controlled design input and independently retained reference. | Separation of design inputs from held-out evaluation evidence, with matching sequence, structure and interface metric definitions. |

The [environment specification](ENVIRONMENT_SPEC.md) defines the scientific scope. Task requirements are stored in [`tasks/<task-id>-<slug>/task.md`](tasks/README.md).

## Selection Criteria

Choose methods using the following criteria:

1. **User constraints:** permitted providers, open-source requirements, access restrictions, computational budget and requested outputs.
2. **Scientific applicability:** target context, antibody format, input requirements and the specific endpoint being evaluated.
3. **Evidence quality:** relevant primary publications, released benchmarks, independent comparisons and documented failure cases.
4. **Reproducibility:** identifiable model or software revisions, accessible dependencies, supported input/output formats and retained native artifacts.
5. **Practical availability:** working access, licensing, hardware requirements and a verified route to execute the selected method.

Consider established and newly released methods using the same criteria. Popularity or recency alone does not establish suitability. Record why a method was selected and any evaluation scope affecting interpretation.

Where multiple approaches are requested, propose up to five distinct, feasible workflow options and prioritize them using comparable evidence, input readiness and resource requirements. Present fewer options when the evidence does not support five. Keep published benchmark performance separate from expectations for the new task.

## Tools used across tasks 001–023

From the saved [run records](runs/README.md), with one row per tool.

| Tool | Use |
| --- | --- |
| AntiBMPNN | Design — propose antibody sequences on a fixed backbone. |
| ProteinMPNN | Design / prediction — generate or score backbone-conditioned sequences. |
| RFdiffusion / RF-antibody workflow | Design — generate backbone and sequence proposals through the recorded platform workflow. |
| AgCDR (Antibody RFD3) | Design — generate antigen-conditioned CDR backbone proposals. |
| DiffAb | Design — jointly propose antibody CDR sequences and structures. |
| IgDesign | Design — redesign antibody CDR sequences while retaining the supplied framework. |
| AbFlow | Design — generate antibody CDR sequences and loop structures. |
| Epitope-AbGen | Design — propose epitope-conditioned antibody CDR structures. |
| PPIFlow | Design — generate antibody or nanobody backbone proposals. |
| IgGM | Design — jointly generate antibody sequences and complex structures. |
| Boltz-2 | Prediction — model antibody–antigen complexes and their confidence scores. |
| Protenix | Prediction — model antibody–antigen complex structures. |
| ESMFold | Prediction — estimate antibody or scFv structures from sequences. |
| ABodyBuilder2 | Prediction — model paired antibody variable-domain structures. |
| ABodyBuilder3 | Prediction — assess antibody variable-domain structures, including retained predictions. |
| ColabFold / AlphaFold2-Multimer | Prediction — model antibody–antigen multimer structures. |
| PRODIGY | Prediction — estimate binding affinity from complex structures. |
| ipSAE | Prediction support — score confidence in predicted protein interfaces. |
| Antibody_Prediction (AB_PROP) | Prediction — obtain antibody property scores through the platform. |
| BioPhi / OASis | Prediction support — score antibody humanness. |
| Aggrescan3D | Prediction — estimate structure-based aggregation propensity. |
| Peptides | Prediction support — calculate sequence-property descriptors. |
| ESM-IF1 | Prediction — score sequence compatibility with a supplied structure. |
| AntiFold | Prediction — score antibody sequence–structure compatibility. |
| ProGen2-Small | Prediction — score sequence likelihood for expression-panel assessment. |
| ESM-2 | Prediction — score masked residue likelihoods for sequence ranking. |
| GearBind / BindDDG | Prediction — estimate mutation effects on protein–protein binding. |
| ThermoMPNN | Prediction — estimate mutation effects on protein stability. |
| FreeSASA | Prediction support — calculate solvent-accessibility baselines. |
| FoldX | Prediction — assess archived binding-energy predictions. |
| STATIUM | Prediction — assess archived statistical binding-energy scores. |
| Rosetta | Prediction — assess archived Rosetta binding-energy scores. |
| Discovery Studio | Prediction — assess archived binding-energy predictions. |
