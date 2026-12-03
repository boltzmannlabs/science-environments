# Agentic Execution Prompt — Independent Imidazole-Based Crop Protection Investigation
**Task ID:** `independent_imidazole_crop_protection`
## Objective
Conduct a complete, independent computational investigation of the provided 32 imidazole derivatives to evaluate their potential as sustainable crop-protection compounds.
The investigation should assess potential antifungal, herbicidal, insecticidal and antibacterial properties, alongside physicochemical suitability, biological target interactions, environmental persistence, biodegradability and ecotoxicity.
Independently design and execute the research workflow. Select appropriate computational methods, prediction models, databases, software and validation procedures based on scientific suitability.
Do not assume that any compound is biologically active. All candidate selections must be supported by computational evidence and scientific reasoning.
## 1. Tool and resource selection
Independently identify and use suitable publicly available computational tools, databases, software and prediction models.
- Search for publicly accessible resources relevant to molecular property prediction, pesticide-likeness, biological activity prediction, protein structure analysis, molecular docking, biodegradability and ecotoxicity.
- Select tools based on scientific suitability, endpoint coverage, reliability and accessibility.
- You may use installed computational tools, open-source software, public web-based resources, APIs, databases and available computational platforms.
- Do not restrict the investigation to a particular platform or software package.
- Do not assume a tool is available without checking its documentation and execution requirements.
- Prefer validated and scientifically established methods.
- Where multiple tools are available, select appropriate complementary methods rather than relying on a single prediction.
- Record exact tool names, versions, models, databases, parameters, sources and execution status.
- If a resource is inaccessible, identify an appropriate alternative and document the substitution.
- Do not fabricate outputs or claim that a tool was executed when it was not.
## 2. Dataset inspection and chemical identity verification
- Locate and inspect the original dataset containing all 32 imidazole derivatives.
- Preserve all 32 original records.
- Verify molecular structures, SMILES, molecular formulas, molecular weights, salts, charges and stereochemistry.
- Identify discrepancies between reported structures and SMILES.
- Resolve chemical identities wherever possible using reliable chemical databases.
- Separate verified neutral molecules from salts and unresolved chemical identities.
- Do not silently modify, discard or replace any original compound.
- Document the reason whenever a compound cannot proceed to a particular analysis.
- Maintain traceability between original compound identifiers and all generated results.
## 3. Physicochemical screening
Calculate the following properties for every chemically eligible compound.
| Property | Screening threshold |
|---|---:|
| Molecular weight | ≤435 Da |
| Rotatable bonds | ≤9 |
| Hydrogen-bond donors | ≤2 |
| Hydrogen-bond acceptors | ≤6 |
| ALogP | ≤6 |
Additional instructions:
- Calculate and report all five properties individually.
- Identify compounds meeting all five criteria.
- Identify compounds exceeding one or more criteria.
- Retain borderline compounds for comparative assessment rather than automatically discarding them.
- Do not use these physicochemical criteria as proof of pesticide activity.
- Calculate additional useful descriptors such as topological polar surface area, aqueous solubility and molecular flexibility wherever appropriate.
- Explain how the properties may affect the intended agricultural application.
## 4. Pesticide-likeness and biological activity assessment
Evaluate the eligible compounds for:
- Fungicidal potential
- Herbicidal potential
- Insecticidal potential
- Antibacterial potential, where scientifically relevant
Use suitable biological activity prediction models and pesticide-likeness assessment methods.
For every compound:
- Generate relevant activity predictions.
- Record prediction scores, endpoints and model details.
- Evaluate model reliability and applicability domain.
- Compare results from complementary models wherever possible.
- Identify possible false positives and uncertain predictions.
- Distinguish pesticide-likeness from actual biological activity.
Do not rank compounds using resemblance scores alone.
## 5. Biological target selection and assessment
Investigate the following seven protein targets as initial targets for the crop-protection investigation.
| Protein target | PDB ID | Intended activity |
|---|---|---|
| Proteinase K | 2PWB | Antifungal |
| Sterol 14α-demethylase (CYP51) | 5EAH | Antifungal |
| Chitinase | 4TXE | Antifungal |
| Glutamate-gated chloride channel | 3RIF | Insecticidal |
| Dopamine transporter | 7WGT | Insecticidal |
| Acetyl-CoA carboxylase (ACCase) carboxyltransferase domain | 3K8X | Herbicidal |
| Peptide deformylase | 1G2A | Antibacterial |
For each target:
1. Verify the PDB structure, organism, protein identity and biological relevance.
2. Explain its biological function and why it may be relevant to the intended agricultural application.
3. Identify the binding site and native ligand wherever available.
4. Assess whether the target is suitable for small-molecule inhibition.
5. Evaluate sequence and structural similarity with corresponding proteins in non-target organisms to investigate potential selectivity risks.
6. Determine whether the available structure is suitable for molecular docking.
7. Identify structural limitations, missing residues, cofactors, metal ions and other preparation requirements.
Do not automatically assume that all seven targets are equally suitable. Critically evaluate their relevance and suitability before proceeding.
If a target is unsuitable, explain why and identify a scientifically justified alternative where possible. Additional targets may be selected when supported by biological evidence.
Do not restrict target selection to these seven proteins if other targets offer stronger biological relevance.
Create `target_selection_rationale.md` documenting the assessment, supporting literature, target suitability, PDB information and final target-selection decisions.
## 6. Protein preparation and molecular docking
For every selected protein target:
- Retrieve and verify the protein structure.
- Identify native ligands and experimentally characterised binding sites wherever available.
- Prepare protein structures carefully.
- Check missing residues, cofactors, metal ions, water molecules, biological assemblies and protonation states.
- Identify appropriate ligand structures and optimise their geometry.
- Perform cognate redocking wherever a suitable native ligand is available.
- Validate the docking protocol using symmetry-aware heavy-atom RMSD.
- Use at least two independent random seeds for validation.
- Assess hydrogen bonds, hydrophobic interactions, electrostatic interactions, metal coordination and relevant binding-site residues.
- Record docking scores, poses, RMSD values and interaction details.
Do not assume a docking score indicates strong binding.
Only interpret candidate docking results when the corresponding docking protocol has passed appropriate validation.
If validation fails, report the failure and do not make unsupported binding or activity claims.
## 7. Environmental assessment
Evaluate eligible compounds for environmental sustainability and potential ecological risks.
**A. Biodegradability**
Assess ready biodegradability using the standard criterion of 60% degradation within 28 days, where the applicable test method supports it.
Record predicted degradation percentage, test or prediction method and reliability.
**B. Environmental persistence**
Assess water, soil and sediment persistence using the following screening reference values where applicable:
| Environmental compartment | Reference half-life |
|---|---:|
| Water | 40 days |
| Soil | 60 days |
| Sediment | 120–180 days |
Clearly state the endpoint-specific interpretation and whether a predicted value indicates a potential persistence concern. Do not apply these values as universal regulatory pass/fail thresholds.
**C. Ecotoxicity**
Evaluate relevant endpoints, including:
- Fish toxicity
- Aquatic invertebrate toxicity
- Algal toxicity
- Honeybee toxicity
- Earthworm toxicity
- Bioconcentration potential
For each prediction, record:
- Model and endpoint
- Predicted value and units
- Applicability-domain status
- Confidence or reliability
- Missing information
- Relevant limitations
Do not classify a compound as environmentally safe solely on the basis of incomplete or out-of-domain predictions.
## 8. Integrated candidate prioritisation
Combine evidence from:
- Chemical identity verification
- Physicochemical screening
- Pesticide-likeness
- Biological activity prediction
- Target relevance and selectivity
- Docking and validation
- Biodegradability
- Environmental persistence
- Ecotoxicity
Develop a transparent prioritisation framework.
Classify compounds into appropriate categories:
1. Potential pesticide candidates requiring experimental validation.
2. Compounds requiring further computational investigation.
3. Compounds prioritised for environmental testing.
4. Compounds with significant predicted liabilities.
5. Compounds with insufficient evidence for classification.
Do not force a lead selection if the evidence does not support one.
## 9. Lead optimisation and derivative generation
Consider generating new derivatives only when:
- A parent compound has credible evidence of biological activity.
- Its biological target and activity hypothesis are sufficiently supported.
- Its physicochemical properties are understood.
- Its environmental liabilities have been assessed.
- A scientifically justified optimisation strategy exists.
If these conditions are not met, do not generate new derivatives. Explain why optimisation would be premature.
## 10. Experimental validation recommendations
For the strongest computational candidates, recommend suitable experimental validation, including:
- Organism-specific antifungal, herbicidal or insecticidal assays.
- Dose-response studies.
- Target-specific biochemical assays.
- Selectivity testing against non-target organisms.
- Ready biodegradability testing.
- Environmental toxicity testing.
Clearly distinguish computational predictions from experimentally confirmed biological activity.
## 11. Required deliverables
Create a new independent output directory without modifying existing files.
Generate the following deliverables:
1. `final_research_report.md` — complete scientific investigation and conclusions.
2. `compound_screening.csv` — all 32 compounds, identity status and physicochemical properties.
3. `activity_predictions.csv` — biological activity and pesticide-likeness predictions.
4. `target_selection_rationale.md` — independently assessed targets and scientific justification.
5. `environmental_assessment.csv` — biodegradability, persistence and ecotoxicity results.
6. `docking_results.csv` — docking scores, poses, interactions and validation status.
7. `target_validation_summary.csv` — cognate redocking and two-seed validation results.
8. `compound_comparison.csv` — integrated compound-level assessment.
9. `recommendations.md` — prioritised next steps and experimental recommendations.
10. `evidence_manifest.md` — tools, models, versions, databases, parameters, commands and reproducibility details.
11. `verification.json` — verification of all generated deliverables and consistency checks.
## 12. Execution and scientific integrity requirements
- Execute the investigation autonomously from dataset inspection through final reporting.
- Design the workflow independently rather than following a predetermined sequence of targets or candidate compounds.
- Include all seven specified targets in the initial assessment, but critically evaluate their suitability.
- Identify and use appropriate publicly available tools and computational resources.
- Do not stop after creating a plan; perform the analyses wherever possible.
- Use scientifically justified thresholds and document their application.
- Preserve all 32 original records and previously generated outputs.
- Never overwrite existing files or previous runs.
- Save all new results in a separate output directory.
- Record exact commands, parameters, software versions, model names and errors.
- Troubleshoot failed analyses without silently changing scientific assumptions.
- Clearly distinguish negative predictions, missing results, failed execution and out-of-domain predictions.
- Verify that all requested deliverables exist and are internally consistent.
## Final reporting requirement
Provide a concise execution summary containing:
- Number of compounds assessed at each stage.
- Number meeting the physicochemical screening criteria.
- Independently assessed protein targets and reasons for their selection.
- Strongest evidence-supported candidates, if any.
- Biological activity prediction findings.
- Docking validation results and failures.
- Environmental assessment findings.
- Unavailable tools, incomplete analyses and limitations.
- Whether any compounds qualify for further lead optimisation.
- Exact path to the new output directory.
Do not claim a compound is an effective or safe pesticide without appropriate experimental evidence.
