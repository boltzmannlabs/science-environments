# Task: task_001_tnp_developability_profiling_panel

**Therapeutic Nanobody Profiler (TNP) developability profiling of a VHH panel**

## Description

Profile a declared set of clinical-stage and lead VHH sequences with nanobody-specific developability metrics (CDR3 compactness, exposed FR2 tetrad, hydrophobic and charge patches) and compare their distributions against the clinical-stage calibration set. Report per-candidate flags and the guideline compliance of each molecule.

## Target and references

- **Pinned Clinical Nanobody Panel:** Caplacizumab (anti-vWF, [PDB 7EOW](https://www.rcsb.org/structure/7EOW)), Ozoralizumab (anti-TNF-α), Sonelokimab (anti-IL-17A/F), Envafolimab (anti-PD-L1, [PDB 5JDS](https://www.rcsb.org/structure/5JDS)), and VHH72 ([PDB 6WAQ](https://www.rcsb.org/structure/6WAQ))
- declared VHH candidate panel with sequences
- TNP metric definitions and guideline thresholds
- clinical-stage calibration reference set

**Antibody format:** Single-domain VHH (nanobody) constructs
**Objective:** Compute nanobody-specific developability descriptors per candidate; report flags against TNP guidelines; keep calibration-set distributions separate from candidate results.

## Published and methodological sources

- **Source:** Characterising nanobody developability to improve therapeutic design using the Therapeutic Nanobody Profiler, Commun Biol 9, 344 (2026), https://doi.org/10.1038/s42003-026-09594-y; web app https://opig.stats.ox.ac.uk/webapps/tnp  
  TNP follows Therapeutic Antibody Profiler (TAP) principles but is tailored to nanobodies because antibody methods are unsuitable for direct application; calibrated on the 36 available clinical-stage nanobody-based drug sequences; examined against experimental developability data for 108 nanobodies expressed as IgG constructs; accounts for absence of light chain, elongated CDR3 loops and exposed framework-2 tetrad
- **Source:** Beyond affinity: AI-supported developability assessment and multi-objective optimization in antibody development, PMC13628136 (2026)  
  Surveys TNP and nanobody-specific criteria; notes Jain et al. 137-antibody benchmark with 12 biophysical measurements and its survivor bias
- **Source:** High-throughput developability assessment of 181 untagged VHH single-domain antibodies, PMC13772841 (2025)  
  Diverse VHH panel with physicochemical characterization, developability acceptance criteria and sequence-feature statistical linkage; hydrophobicity associated with poor pharmacokinetics, high viscosity and non-specific interactions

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
**Directory:** `results/task_001_tnp_developability_profiling_panel/<run_id>/`

- `designed_sequences.fasta` or `constructs.fasta`: candidate/construct sequences with identifiers.
- `candidates.csv`: full candidate inventory with stable IDs, validity status and scoring status.
- `metrics.csv`: calculated measurements with metric definitions, units and evaluated population.
- `shortlist.csv`: selected candidates with ranks and the declared selection rule.
- `metrics.json`: input/design validity checks, methods, parameters, hashes and exclusions.
- `benchmark_comparison.csv`: paper-reported reference values and newly calculated values in separately scoped records.
- `report.md`: input preparation, actual execution, property distributions, comparison scope and evaluation limits.
- Supporting structures, residue maps, native tool outputs and execution logs.

## Repository traceability

- task_id: `task_001_tnp_developability_profiling_panel`
- Environment: `nanobody_therapeutic_engineering`
- [Benchmark reference](../../benchmark/definitions/task_001_tnp_developability_profiling_panel/reference.md)
- [Execution records](../../runs/task_001_tnp_developability_profiling_panel/)
