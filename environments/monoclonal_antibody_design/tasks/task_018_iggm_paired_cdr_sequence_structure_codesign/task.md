# Task: task_018_iggm_paired_cdr_sequence_structure_codesign

**VISTA / SNS-101: Six-CDR Sequence/Structure Reconstruction**

## Description

Reconstruct all six CDR sequences and the antibody-bound conformation of SNS-101 against the human VISTA extracellular domain in PDB 8TBQ. Preserve the paired SNS-101 framework sequences and native CDR lengths. Return candidate VH/VL pairs, complex structures and CDR-resolved recovery measurements. This is a new human-target evaluation case using IgGM-style endpoints; its results must be reported separately from the original ICLR 2025 test-set averages.

## Target

**Target:** Human VISTA (VSIR), deposited extracellular-domain construct in [PDB 8TBQ](https://www.rcsb.org/structure/8TBQ)\
**Reference Antibody:** SNS-101\
**Reference Complex:** 8TBQ, author chains H (heavy), L (light), P (VISTA)\
**Starting Framework:** Paired SNS-101 VH/VL framework sequences extracted from that complex\
**Epitope:** VISTA residues within 4.5 Å of native CDR heavy atoms in the H/L/P reference complex\
**Editable Regions:** IMGT H1, H2, H3, L1, L2 and L3; retain native loop lengths\
**Antibody Format:** Paired variable domains in the reference Fab context\
**Objective:** Joint six-CDR sequence and antibody–antigen structure reconstruction\
**Benchmark Track:** Custom VISTA case; structure released on 20 March 2024

## Starting Inputs

- Retrieve 8TBQ and select author chains H/L/P; retain author-to-label chain mapping and the deposited target substitutions. Record resolved glycans and the antigen context retained for clash evaluation.
- Extract full paired variable-domain sequences and IMGT-number all six CDRs. Save the residue mask and the evaluator-derived 4.5 Å epitope list with source structure hashes.
- For the primary track, provide antigen coordinates, epitope residue identities and framework sequences. Withhold native CDR identities and all native antibody coordinates from generation.
- Generate five samples per method with fixed seeds. A track initialized with a predicted complex must name the predictor and preserve its inputs; report that track separately.

## Design Constraints

- Preserve every framework residue, chain pairing, native CDR lengths and required disulfides. Mask the six CDR sequences together.
- Use one declared preparation of the VISTA construct for all methods. Keep deposited substitutions and resolved glycans traceable to the reference.
- Record the actual design checkpoint, code revision and initialization. The repository revision linked in the literature includes a later foundation-model update and does not identify the ICLR 2025 checkpoint by itself.
- Freeze candidate ranks before reference scoring. Verify related-template and training exposure before describing this custom case as held out.

## Evaluation Metrics

| Criterion | Measurements and Evidence | Evaluation Rule |
| --- | --- | --- |
| Sequence recovery | AAR independently for H1/H2/H3/L1/L2/L3 | Evaluate the frozen IMGT masks and identify each sampled candidate. |
| Loop conformation | Per-CDR backbone RMSD in Å | Use N/Cα/C/O atom correspondence and a declared common alignment; record deviations from the source implementation. |
| Complex quality | Epitope contacts, antigen clashes and loop geometry | Evaluate the same VISTA construct and saved reference mapping for every method. |
| Constraint compliance | Framework edits, pair identity and disulfide geometry | Exclude candidates that violate the declared six-CDR scope. |

Source references: [IgGM, ICLR 2025 paper](https://proceedings.iclr.cc/paper_files/paper/2025/file/fa5b423e24b442180bcd4e13ae75a27f-Paper-Conference.pdf), [author results page](https://iggm.rubo.wang/), [TencentAI4S/IgGM @ `06abc563b3fc`](https://github.com/TencentAI4S/IgGM/tree/06abc563b3fc8c7ea020543add16b69b6f8a1c8d).

Computational reference: [task-specific benchmark](../../benchmark/definitions/task_018_iggm_paired_cdr_sequence_structure_codesign/reference.md).

## Expected Output

**Format:** `antibody_design_bundle`\
**Directory after execution:** `results/task_018_iggm_paired_cdr_sequence_structure_codesign/<run_id>/`

The following files describe the required deliverables for a future recorded run:

- `run.json`: scientific configuration, input identities, tools, parameters and artifact paths.
- `report.md`: performed methods, calculated findings, comparison scope and supporting artifact links.
- `candidates.csv`: complete candidate or variant inventory with stable IDs and scoring status.
- `shortlist.csv`: selected candidates, their ranks and the declared selection rule.
- `sequences.fasta`: paired VH/VL sequence records linked to candidate IDs.
- `metrics.csv`: calculated measurements with metric definitions, units and evaluated population.
- `benchmark_comparison.csv`: paper-reported reference values and newly calculated values in separately scoped records.
- `structures/`: generated or evaluated models when structural methods are used.
- `raw/`: native tool outputs and numerical scoring evidence.

For a completed run, retain methods and prepared inputs under `runs/task_018_iggm_paired_cdr_sequence_structure_codesign/<run_id>/` and Agent-Scientist settings under `config/tasks/task_018_iggm_paired_cdr_sequence_structure_codesign/<run_id>.json`, following the [environment specification](../../ENVIRONMENT_SPEC.md).

The matching benchmark folder currently contains the published `reference.md`. Add `comparison.md` and `figures/` only after a completed calculation supplies the results.

## Important Instructions

- Select design methods independently; IgGM defines the literature comparison and is not a mandatory generator.
- Keep custom 8TBQ results separate from the source SAb-2023H2-Ab aggregates. The 2024 structure is outside the original 2023H2 release window.
- Sequence recovery and structural reconstruction do not establish the pH-selective binding behavior reported for SNS-101.

## Repository traceability

- task_id: `task_018_iggm_paired_cdr_sequence_structure_codesign`
- Environment: `monoclonal_antibody_design`
- [Benchmark reference](../../benchmark/definitions/task_018_iggm_paired_cdr_sequence_structure_codesign/reference.md)
- [Execution records](../../runs/task_018_iggm_paired_cdr_sequence_structure_codesign/)
