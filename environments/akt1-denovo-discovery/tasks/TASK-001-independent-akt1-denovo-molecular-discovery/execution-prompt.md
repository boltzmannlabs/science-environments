# Preserved execution prompt — TASK-001

Preserved verbatim from the original task request (received 2026-12-15). This
is the prompt the run was executed against; tables that were flattened in the
original message stream are rendered as markdown tables. Content is otherwise
unchanged. Task ID: `independent_akt1_denovo_discovery`.

---

Independent Research Task — De Novo Molecular Discovery Against AKT1

Task ID: independent_akt1_denovo_discovery

## Research Objective

Conduct an independent, end-to-end computational research investigation to
discover novel small molecules with promising inhibitory potential against the
human AKT1 protein.

The central objective is to investigate whether computational molecular design
and generative approaches can identify previously unexplored chemical
structures that satisfy important molecular, physicochemical and
target-specific requirements.

The investigation must be conducted independently, from scientific hypothesis
development to final candidate identification and evaluation.

You are expected to formulate your own research strategy, identify appropriate
scientific resources, select and use the necessary computational tools, execute
the investigation and critically evaluate the results.

Do not simply reproduce an existing published workflow. Develop an independent
scientific approach to achieve the research objective.

## 1. Scientific Hypothesis Generation

Begin by independently formulating scientific hypotheses relevant to the
research objective.

Your hypotheses should explore questions such as:

- Can computational molecular design produce chemically valid and structurally
  novel molecules with favourable drug-like properties?
- Can target-specific molecular design improve the likelihood of identifying
  molecules with promising AKT1 inhibitory potential?
- Is it possible to identify novel molecular structures that simultaneously
  satisfy physicochemical requirements and demonstrate favourable computational
  evidence of target interaction?

You must:

- Generate at least three scientifically meaningful and testable hypotheses.
- Explain the scientific reasoning behind each hypothesis.
- Identify what observations would support or contradict each hypothesis.
- Define measurable criteria for evaluating the hypotheses.
- Avoid assuming that the hypotheses are correct before conducting the
  investigation.
- Save the hypotheses and their scientific justification as a separate research
  artefact.

## 2. Target and Research Scope

Primary biological target: Human AKT1 (Protein Kinase B alpha).

Target identifier: CHEMBL4282.

The investigation should focus on identifying novel small-molecule candidates
with potential inhibitory activity against AKT1.

The research must prioritise:

- De novo molecular discovery rather than merely retrieving known inhibitors.
- Chemical novelty and structural diversity.
- Molecular validity and synthesizability.
- Favourable physicochemical characteristics.
- Predicted AKT1 inhibitory potential.
- Credible computational evidence supporting candidate prioritisation.

Previously known AKT1 inhibitors may be used as reference compounds or for
scientific comparisons, but the final proposed candidates should not simply
reproduce known compounds.

## 3. Molecular Design and Chemical Constraints

The final candidate molecules should satisfy the following preferred
physicochemical requirements.

| Molecular property | Desired range |
| --- | --- |
| Molecular weight | 150–500 Da |
| Heavy atoms | 15–45 |
| Hydrogen-bond donors | 0–5 |
| Hydrogen-bond acceptors | 0–10 |
| LogP | 0–5 |
| Rotatable bonds | 0–10 |
| Topological polar surface area | 20–140 Å² |
| Quantitative Estimate of Drug-likeness (QED) | ≥ 0.5 |

Additional requirements:

- Candidates should generally comply with Lipinski's Rule of Five.
- Candidates should preferably satisfy Veber's drug-likeness criteria.
- Molecules should have chemically valid structures and reasonable valence
  states.
- Avoid chemically unstable, highly reactive or obviously problematic
  structures.
- Consider synthetic accessibility when evaluating the final candidates.
- Avoid excessive molecular complexity without a scientifically justified
  reason.

These are preferred design constraints. Any deviations must be documented and
scientifically justified rather than silently ignored.

## 4. Novelty and Chemical Diversity Requirements

The investigation must prioritise genuinely new molecular structures.

The final candidates should:

- Be absent as exact structures from the relevant training datasets.
- Demonstrate meaningful structural differences from known AKT1 inhibitors.
- Avoid simple duplication of known compounds.
- Maintain diversity across the final candidate collection.
- Use molecular similarity assessment to quantify novelty.

Preferred novelty criteria:

- Exact-structure novelty: 100% of shortlisted candidates should be absent from
  the reference training collection.
- Maximum Tanimoto similarity to a known reference molecule: preferably below
  0.4.
- Report candidates with nearest-neighbour similarity between 0.4 and 0.6
  separately for further examination.
- Identify close structural analogues rather than treating every non-identical
  SMILES as a genuinely novel molecule.

The novelty assessment must consider both the general chemical reference
collection and known AKT1-active compounds.

## 5. Target-Specific Activity Requirements

The final candidates should demonstrate promising predicted inhibitory
potential against AKT1.

Use experimentally supported target-specific information as the scientific
reference for evaluating activity.

| Parameter | Desired requirement |
| --- | --- |
| Reference bioactivity threshold | pChEMBL ≥ 6 |
| Equivalent IC₅₀, where applicable | ≤ 1 µM |
| Preferred predicted pIC₅₀ | ≥ 6 |
| Preferred predicted activity probability | ≥ 0.70, where calibrated |

Important considerations:

- Distinguish experimental activity from computationally predicted activity.
- Do not interpret a classification probability as a predicted IC₅₀.
- Report prediction confidence and applicability limitations.
- Do not consider a favourable prediction sufficient evidence of actual
  biological inhibition.
- Consider the reliability of the underlying prediction method.

## 6. Target Interaction Requirements

The final candidates should have a plausible interaction profile with the AKT1
target.

The investigation should establish whether the proposed molecules demonstrate
favourable predicted binding characteristics.

| Parameter | Desired requirement |
| --- | --- |
| Preferred docking score | ≤ −8.0 kcal/mol |
| Cognate redocking RMSD, if applicable | ≤ 2.0 Å |

The evaluation should consider more than numerical docking scores.

The final candidate assessment should account for:

- Binding-site compatibility.
- Protein–ligand interaction quality.
- Hydrogen-bonding interactions.
- Hydrophobic interactions.
- Steric compatibility.
- Comparison with relevant reference compounds.
- Reliability of the computational assessment.

The selected candidates should have scientifically plausible binding modes
rather than being ranked solely by an isolated docking score.

## 7. Research Execution Expectations

Conduct the investigation autonomously.

You have the freedom to determine:

- Which publicly accessible scientific databases and datasets are appropriate.
- Which molecular design and generative approaches are suitable.
- Which computational models and algorithms should be developed or applied.
- Which molecular representations are most appropriate.
- Which software packages and computational tools are required.
- How to assess chemical validity, novelty and molecular diversity.
- How to evaluate target-specific activity.
- How to assess molecular interactions and prioritise final candidates.
- How to validate the reliability of the resulting predictions.

Use available computational resources and tools wherever appropriate.

You are not restricted to a particular software package or modelling
architecture. Select methods based on scientific justification, computational
feasibility and expected reliability.

Do not stop after proposing a research plan. Execute all scientifically
feasible parts of the investigation.

If a resource, calculation or tool is unavailable, identify the limitation and
investigate an appropriate alternative.

Do not fabricate experimental results, molecular structures, predictions or
completed calculations.

## 8. Final Research Outcomes

The investigation should aim to produce:

- A scientifically justified set of initial hypotheses.
- A reproducible collection of independently generated molecular structures.
- A quantitative assessment of molecular validity, uniqueness and novelty.
- A comprehensive evaluation of physicochemical properties.
- Evidence of target-specific predicted inhibitory potential.
- Computational evidence supporting plausible AKT1 interactions.
- A prioritised collection of the most promising novel candidate molecules.

Generate at least 10,000 raw molecular samples where computationally feasible.
If this is not achievable, report the actual number generated and explain the
limitation.

Do not force a predetermined number of final candidates. The number of
shortlisted molecules should depend on the quality of the available evidence.

## 9. Final Evaluation Criteria

The final investigation will be evaluated using the following measurable
outcomes.

| Evaluation category | Required result |
| --- | --- |
| Hypothesis generation | At least 3 testable scientific hypotheses |
| Molecular generation | Target of ≥ 10,000 raw samples, where feasible |
| Molecular validity | Report percentage of chemically valid molecules |
| Uniqueness | Report percentage of unique valid molecules |
| Novelty | Report exact and similarity-based novelty |
| Molecular diversity | Quantitative diversity assessment |
| Molecular weight | Preferred range 150–500 Da |
| Heavy atoms | 15–45 |
| H-bond donors | 0–5 |
| H-bond acceptors | 0–10 |
| LogP | 0–5 |
| Rotatable bonds | 0–10 |
| TPSA | 20–140 Å² |
| QED | Preferred ≥ 0.5 |
| Target activity | Preferred predicted pIC₅₀ ≥ 6 |
| Predicted activity probability | Preferred ≥ 0.70, if calibrated |
| Docking score | Preferred ≤ −8.0 kcal/mol |
| Docking validation | RMSD ≤ 2.0 Å, where applicable |
| Final candidates | Molecule-level evidence and ranking |

Report the number of molecules satisfying each criterion and the number
remaining after applying combined selection requirements.

Do not hide failed candidates or unfavourable results.

## 10. Required Research Artefacts

Save the investigation in a new, independently created output directory.

The final directory should contain:

- hypothesis_generation.md
- research_strategy.md
- dataset_manifest.md
- data_quality_report.md
- model_selection_and_configuration.md
- generated_molecules.csv
- generated_molecules.sdf
- molecular_validity_and_novelty.csv
- physicochemical_properties.csv
- target_activity_predictions.csv
- target_interaction_results.csv
- final_candidate_ranking.csv
- hypothesis_evaluation.md
- execution_log.md
- final_research_report.md

Preserve the relevant intermediate data, molecular structures, computational
outputs and model artefacts needed to verify the investigation.

Every final candidate must have a traceable identifier, molecular structure,
SMILES representation, calculated properties and supporting evaluation results.

## 11. Scientific Integrity and Reporting

Maintain complete traceability of generated molecules and their evaluation
results.

Record the datasets, software versions, model configurations and important
computational parameters used.

Preserve intermediate results and failed execution records.

Clearly distinguish completed, partially completed and unsuccessful work.

Report the number of molecules at each relevant evaluation point.

Do not overwrite previous investigations.

Do not present computational predictions as experimentally verified findings.

Do not claim experimental AKT1 inhibition without biochemical validation.

Explain unexpected findings, limitations and uncertainties.

Evaluate the initial hypotheses against the actual findings.

At the end, provide a consolidated scientific report explaining the research
approach, major findings, quantitative results, final shortlisted candidates,
limitations and the extent to which the initial hypotheses were supported.

Ultimate research goal: Independently discover novel, chemically valid and
drug-like molecular structures with promising computational evidence of AKT1
inhibitory potential, while establishing whether the generated candidates
satisfy the specified molecular and target-interaction requirements.
