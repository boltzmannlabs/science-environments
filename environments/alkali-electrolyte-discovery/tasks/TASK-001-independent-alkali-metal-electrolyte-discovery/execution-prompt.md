# Independent Agent Scientist Investigation: Discovery of Alkali-Metal Battery Electrolyte Candidates

## 1. Research Objective

Conduct an independent, end-to-end computational investigation to identify and evaluate promising molecular candidates for next-generation alkali-metal battery electrolytes.

The objective is to independently develop a scientifically justified research hypothesis, discover suitable molecular datasets, design the computational workflow, execute the investigation, validate promising candidates and produce a complete research report.

Approach this as a fresh scientific investigation rather than reproducing an existing paper or following a predefined workflow.

## 2. Independent Hypothesis Generation

Before starting major computational work:

- Independently identify the scientific problem and research gap.
- Generate a clear, testable scientific hypothesis.
- Explain the scientific reasoning behind the hypothesis.
- Identify the molecular characteristics and properties that may contribute to electrolyte suitability.
- Define measurable criteria that would support or falsify the hypothesis.
- Save the hypothesis before proceeding with major calculations.

Do not simply assume that a molecule with favourable electronic or thermodynamic properties will automatically function as a practical electrolyte.

## 3. Independent Research and Workflow Design

Independently determine:

- Which molecular datasets are appropriate.
- How candidate molecules should be collected and prepared.
- Which computational and machine-learning approaches are scientifically justified.
- Which molecular descriptors and properties should be evaluated.
- How candidate molecules should be screened, ranked and validated.
- Which available tools and computational methods are suitable.
- How computational limitations and unavailable methods should be handled.

Do not rely on a predefined paper, DOI, supplementary information, or an externally supplied workflow. Do not simply reproduce another study's methodology.

The workflow should be designed based on the scientific objective and available computational resources.

## 4. Mandatory Screening Criteria

Evaluate candidate molecules against the following strict criteria:

1. **Formation enthalpy:** ΔHf < 0 kcal/mol.
2. **GW LUMO energy:** LUMO > −2.00 eV.
3. **GW HOMO energy:** HOMO < −6.65 eV.
4. **High-accuracy thermochemical validation:** The candidate must demonstrate a converged, scientifically validated negative formation enthalpy using G4MP2 or a scientifically justified alternative if G4MP2 is unavailable.

Important:

- Apply strict inequalities. Values equal to the thresholds do not pass.
- Verify units, reference conventions and computational consistency.
- Do not round values before applying thresholds.
- Missing values must be classified as unevaluated, not passed.
- Distinguish between screening results and independently validated results.
- Do not change the thresholds to improve the number of successful candidates.

## 5. Molecular Quality and Validity

Ensure that all candidate structures:

- Have valid and interpretable molecular representations.
- Satisfy chemically reasonable valence requirements.
- Have consistent formal charges and molecular composition.
- Do not contain unintended disconnected fragments.
- Are checked for duplicate structures.
- Have stable identifiers throughout the investigation.
- Have unusual elements, isotopes or charge states explicitly flagged.

Prioritise chemically plausible molecular candidates and document any exclusions.

## 6. Computational Investigation

Design and execute an appropriate computational investigation covering:

- Molecular dataset preparation and quality control.
- Molecular property evaluation.
- Machine-learning model development and validation, where appropriate.
- Large-scale candidate screening.
- Applicability-domain and prediction-confidence assessment.
- Thermochemical calculations and validation.
- Electronic-property assessment.
- Structural stability analysis.
- Further relevant electrochemical and molecular-property evaluation.

Use appropriate computational methods based on scientific justification and available resources.

If a requested method is unavailable, identify the limitation, investigate scientifically defensible alternatives and document any methodological deviation. Never claim that an alternative method is equivalent to the original method without justification.

## 7. Candidate Selection and Validation

Identify the strongest candidates based on the combined evidence rather than a single favourable property.

For each shortlisted candidate, report:

- Molecular identifier and SMILES.
- Formation enthalpy.
- HOMO and LUMO values.
- Relevant electronic and thermochemical properties.
- Structural stability and validation results.
- Any additional evaluated electrolyte-relevant properties.
- Computational method and level of theory.
- Convergence status and calculation failures.
- Limitations and confidence in the result.

Clearly distinguish candidates that passed initial screening from those that underwent higher-level computational validation.

## 8. Execution Requirements

- Begin with a fresh investigation and independently develop the workflow.
- Audit the available environment and computational resources.
- Do not assume that a tool or method is available without verifying it.
- Execute the workflow systematically and preserve intermediate results.
- Avoid unnecessary repetition of completed calculations.
- Record all failed calculations and debugging attempts.
- Maintain reproducible records of datasets, scripts, parameters and outputs.
- Do not silently skip incomplete stages.
- Do not fabricate missing results or report unexecuted calculations as completed.
- Save all important research artifacts in the investigation workspace.

## 9. Mandatory Planning and Research Artifacts

Before major computation, create and save:

1. `research_hypothesis.md`
2. `research_planning.md`
3. `workflow_design.md`
4. `tool_selection_rationale.md`
5. `execution_plan.md`

During and after execution, maintain:

6. `workflow_execution_log.md`
7. `workflow_deviation_report.md`
8. `final_workflow_summary.md`

The hypothesis and planning documents must reflect the actual reasoning and decisions made before major computational execution.

## 10. Final Deliverables

Produce a comprehensive final report containing:

- Research objective and scientific background.
- Research gap and generated hypothesis.
- Hypothesis justification and falsification criteria.
- Dataset discovery and preparation.
- Molecular quality-control procedures.
- Complete workflow and screening strategy.
- Machine-learning models and validation metrics, if used.
- Screening thresholds and candidate counts.
- Computational methods and calculation details.
- Thermochemical and electronic-property validation.
- Final candidate ranking and supporting evidence.
- Failed calculations, corrections and workflow deviations.
- Computational resource limitations.
- Scientific interpretation of the results.
- Limitations and remaining uncertainties.
- Recommended next scientific steps.

Also provide structured result files, candidate tables, calculation records and verification artifacts.

## 11. Scientific Integrity and Final Evaluation

The final outcome must be based on actual executed calculations and saved evidence.

Clearly distinguish:

- Completed work.
- Partially completed work.
- Unperformed work.
- Failed calculations.
- Predicted properties.
- Independently validated properties.

Do not overstate the practical suitability of any candidate based solely on computational screening.

The ultimate goal is to independently discover, screen and validate promising alkali-metal battery electrolyte candidates through a reproducible and scientifically defensible computational investigation.
