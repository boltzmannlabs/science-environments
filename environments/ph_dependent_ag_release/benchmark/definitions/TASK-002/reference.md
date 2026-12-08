# Benchmark: 40G5c anti-CD3 pH-responsive variants

**Task ID:** `TASK-002`

**Task:** [TASK-002 CD3 antibody pH-dependent conformational clusters](../../../tasks/TASK-002-cd3-antibody-ph-dependent-conformational-clusters/task.md)

## Published results

**Source:** La Sala et al., mAbs 2026, 18(1):2658902. DOI 10.1080/19420862.2026.2658902; PMCID PMC13128029.

SPR KD values (monovalent one-armed IgG; pH 6.0 / pH 7.4, nM): parent 40G5c 29.8 / 31.9; T89D 177 / not determined; Q90E 101 / 743; I93H 53.5 / 114; Q90E/I93H 304 / not determined (Table 1).

Conformational cluster counts from bias-exchange metadynamics (physiological pH 7.4 / acidic pH 5.0): parent 167 / 126; T89D 278 / 143; Q90E 316 / 87; I93H 108 / 142; Q90E/I93H 267 / 204.

The published mutations are modeled as deliberately imposed charge contrasts (mechanistic probes), not established physical titration transitions within this pH range.

## Evaluation criteria

| Criterion | Comparison requirement | Acceptance boundary |
| --- | --- | --- |
| Cluster counts | Correct-target trajectories; frozen loop atom set, alignment and 1.2 A hierarchical average-linkage clustering | Wrong-target historical simulations and static single structures are non-comparable |
| Orientation metrics | Unbiased combined-trajectory ensembles with defined domain frames | One minimized geometry per system is non-comparable |
| Binding selectivity | Experimental SPR values | "Not determined" is missing data, not zero or infinite; static protonation fractions are not KD |
| pH conditions | Simulations at 5.0/7.4; SPR at 6.0/7.4 | The two pH sets are not interchangeable |

Post-hoc comparison records live under `benchmark/evaluation/TASK-002/comparisons/`.
