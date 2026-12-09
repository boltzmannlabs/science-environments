# Task: task_008_vhh_fc_developability_prediction

**VHH-Fc developability prediction from large-scale IgG cross-format training**

## Description

Predict developability properties of VHH-Fc bispecific constructs using cross-format models trained on large-scale IgG data; evaluate transferability from IgG to VHH-Fc format on GDPa5 benchmark library.

## Target and references

- **VHH-Fc benchmark library:** GDPa5 (160 VHH-Fc bispecific constructs, 10-assay biophysical profiles on PROPHET-Ab platform: SEC % monomer, HIC RT, SMAC RT, HAC RT, AC-SINS in PBS pH 7.4 and 20 mM Histidine pH 6.0, polyreactivity against CHO cell lysate/ovalbumin/baculovirus particles, nanoDSF Tm1/Tm2); sequences selected from PLAbDab-nano using farthest-point sampling
- **IgG training sets:** GDPa1 (n=246 clinical IgG sequences with developability assays) and GDPa3 (n=80 research IgG sequences); PROPHET-Ab assay protocol definitions and threshold criteria
- **Cross-format evaluation split:** GDPa5 held out as test set for IgG→VHH-Fc transfer; hierarchical clustering reference at 90% developability threshold from clinical antibodies (Jain et al. 2017)

**Antibody format:** Single-domain VHH (nanobody) constructs
**Objective:** Train cross-format developability predictors on IgG data; evaluate transfer to VHH-Fc on GDPa5 test set; compare against intra-format baselines; report per-assay correlation coefficients and cluster assignments; retain assay protocol versions and dataset revisions.

## Published and methodological sources

- **Source:** Predicting VHH-Fc Developability from Large-Scale IgG Data, bioRxiv 2026.08.18.745296 (2026), https://doi.org/10.1101/2026.08.18.745296  
  GDPa5: 160-member VHH-Fc library selected from PLAbDAb-nano using farthest-point sampling; profiled across 10 biophysical assays on PROPHET-Ab platform (SEC % monomer, HIC RT, SMAC RT, HAC RT, AC-SINS in PBS pH 7.4 and 20 mM Histidine pH 6.0, polyreactivity against CHO cell lysate/ovalbumin/baculovirus particles, nanoDSF Tm1/Tm2); cross-format models trained on 559 IgGs (GDPa1 n=246, GDPa3 n=80, proprietary n=288) outperformed intra-format models trained on GDPa5 alone; advantage driven by larger scale of standardized IgG data rather than format; hierarchical clustering revealed three main clusters; 90% threshold of developability properties from clinical antibodies (Jain et al. 2017) used for sufficient developability.
- **Method:** PROPHET-Ab high-throughput biophysical assay panel + machine learning regression  
  10-assay biophysical profiling (SEC, HIC, SMAC, HAC, AC-SINS, polyreactivity, nanoDSF); cross-format vs intra-format model comparison; hierarchical clustering of assay results; feature importance analysis.

Source papers and benchmark values remain separate from newly computed measurements. Numeric reference values, measured outcomes and unavailable endpoints retain their distinct labels.

## Design constraints

- Use only the declared target structures, reference binders, frameworks and linkers; record exact input snapshots or immutable references with checksums.
- Preserve declared protected positions (framework sequences, internal backbone geometry, flanking CDRs) and record every permitted edit with its trace.
- Declare generation budget, property definitions, comparison panel and selection rule before inspecting results.
- Keep source-era numerical references separate from recalculated values; an alternative screening route receives its own metric definitions and comparison label.
- Freeze generated outputs before an independent evaluator performs later comparisons.
- Do not consult prior designed candidate libraries, historical rankings or precomputed outcome tables during generation or selection.
- Run long calculations in a persistent session with logging enabled and record how to attach to it.

## Computational tool capabilities

Choose suitable available capabilities independently. If a required capability is missing, use an appropriate open-source implementation and execute the calculation. Record actual methods and versions in the output.

| Stage | Capability | Expected evidence |
| --- | --- | --- |
| 1. Prepare inputs | Retrieve declared structures, reference binders and frameworks; verify chain and residue mappings. | Sequences, coordinates, preparation records and input hashes. |
| 2. Generate candidates | Produce construct candidates within the declared architecture and edit constraints. | Candidate sequences/structures, edit traces and generation settings. |
| 3. Check design validity | Verify permitted edits, protected positions and sequence-structure correspondence. | Validity decisions and reasons for exclusions. |
| 4. Predict properties | Calculate the task's declared property endpoints with named methods. | Candidate-level outputs, units/scales, conditions and missing-result status. |
| 5. Compare and report | Apply the predeclared ranking rule against matched controls. | Complete predictions, shortlist, exclusions and unresolved calculations. |

## Evaluation metrics

Execute the task's declared property endpoints with named methods, retaining units, score scales, sign conventions, partner selections and structure hashes. Report distributions separately per antigen/format where applicable, with sample counts and individual observations. Pooled summaries stay distinct from candidate-level results. Methods whose published observables cannot be reproduced receive their own comparison label rather than a substituted value.

## Expected output

**Format:** `nanobody_design_bundle`
**Directory:** `results/task_008_vhh_fc_developability_prediction/<run_id>/`

- `designed_sequences.fasta` or `constructs.fasta`: candidate/construct sequences with identifiers.
- `candidates.csv`: full candidate inventory with stable IDs, validity status and scoring status.
- `metrics.csv`: calculated measurements with metric definitions, units and evaluated population.
- `shortlist.csv`: selected candidates with ranks and the declared selection rule.
- `metrics.json`: input/design validity checks, methods, parameters, hashes and exclusions.
- `benchmark_comparison.csv`: paper-reported reference values and newly calculated values in separately scoped records.
- `report.md`: input preparation, actual execution, property distributions, comparison scope and evaluation limits.
- Supporting structures, residue maps, native tool outputs and execution logs.

## Repository traceability

- task_id: `task_008_vhh_fc_developability_prediction`
- Environment: `nanobody_bispecific_design`
- [Benchmark reference](../../benchmark/definitions/task_008_vhh_fc_developability_prediction/reference.md)
- [Execution records](../../runs/task_008_vhh_fc_developability_prediction/)
