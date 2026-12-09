# Task: task_009_dvd_ig_and_igg_scfv_inner_domain_steric_hindrance

**DVD-Ig, CODV-Ig and IgG-scFv Linker Length and Inner-Domain Steric Accessibility**

## Description

Model N-terminal dual-variable-domain (DVD-Ig / CODV-Ig) and C-terminal IgG-scFv bispecific constructs across linker lengths (short 5–6 aa vs. long 12–15 aa) and domain orders (Outer-A/Inner-B vs. Outer-B/Inner-A) to predict inner-domain steric occlusion and simultaneous dual-antigen binding.

## Target

**Targets:** Dual-target symmetric tetravalent bispecific (Outer Fv + Inner Fv)\
**Format:** DVD-Ig, CODV-Ig, and IgG-scFv (N- or C-terminal appended)\
**Primary Reference / Dataset:** 2020–2025 computational MD/SAXS/docking studies on DVD-Ig, CODV-Ig, and IgG-scFv steric hindrance & linker geometry\
**Objective:** Eliminate inner-domain affinity loss caused by outer-domain steric crowding via computational linker and domain-order optimization

## Starting Inputs

- Load both parental Fv–antigen complexes and candidate VH/VL linker pairs (e.g., ASTKGP / TVAAP short vs. ASTKGPSVFPLAP / TVAAPSVFIFPP long).

## Design Constraints

- Evaluate both domain orientations (A-outer/B-inner and B-outer/A-inner) across at least two linker lengths.
- Test simultaneous dual-antigen occupancy (Antigen A + Antigen B bound concurrently).

## Evaluation Metrics

| Criterion | Measurement | Evaluation Rule |
| --- | --- | --- |
| Steric clearance | Heavy-atom clash count between outer Fv and inner-bound antigen (target = 0) | Evaluated over structural ensemble / MD frames. |
| Accessible geometry | Inner-paratope solvent-accessible cone angle (deg) and buried surface area retention (%) | Compared against unfused parental Fab. |
| Simultaneous binding | Ternary/quaternary complex ipTM and interface ddG shift (<0.5 kcal/mol) | Verifies both arms can engage concurrently. |

Source references: Wu et al. (*Nat Biotechnol* 2007) DVD-Ig; Steinmetz et al. (*mAbs* 2016) CODV-Ig; 2020–2025 MD/SAXS linker-geometry studies.

Computational reference: [task-specific benchmark](../../benchmark/definitions/task_009_dvd_ig_and_igg_scfv_inner_domain_steric_hindrance/reference.md).

## Expected Output

**Format:** `bispecific_design_bundle`\
**Directory after execution:** `results/task_009_dvd_ig_and_igg_scfv_inner_domain_steric_hindrance/<run_id>/`

- `run.json`: scientific configuration, input identities, tools, parameters and artifact paths.
- `report.md`: performed methods, calculated findings, comparison scope, limitations and artifact links.
- `candidates.csv`: complete construct/variant inventory with stable IDs and evaluation status.
- `shortlist.csv`: selected constructs with ranks and declared selection rule.
- `metrics.csv`: quantitative computational measurements with metric definitions, units and evaluated population.
- `benchmark_comparison.csv`: paper-reported reference values and newly calculated values in separately scoped records.
- `provenance.json`: SHA-256 checksums for all produced artifacts linked to `task_id` and `run_id`.
- `structures/` and `raw/`: predicted multimer/complex structures and native tool outputs.

For a completed run, retain methods and prepared inputs under `runs/task_009_dvd_ig_and_igg_scfv_inner_domain_steric_hindrance/<run_id>/` and configuration under `config/tasks/task_009_dvd_ig_and_igg_scfv_inner_domain_steric_hindrance/<run_id>.json`, following the [environment specification](../../ENVIRONMENT_SPEC.md).

## Repository traceability

- task_id: `task_009_dvd_ig_and_igg_scfv_inner_domain_steric_hindrance`
- Environment: `bispecific_antibody_design`
- [Benchmark reference](../../benchmark/definitions/task_009_dvd_ig_and_igg_scfv_inner_domain_steric_hindrance/reference.md)
- [Execution records](../../runs/task_009_dvd_ig_and_igg_scfv_inner_domain_steric_hindrance/)
