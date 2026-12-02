# Benchmark: Fc Heterodimer Design and Structural Agreement

**Benchmark ID:** `BM-005`

**Task ID:** `TASK-005`

**Task:** [IgG Fc heterodimer design](../../../tasks/TASK-005-fc-heterodimer-design/task.md)

## Published Results

**Source:** Leaver-Fay et al., [Computationally Designed Bispecific Antibodies Using Negative State Repertoires](https://doi.org/10.1016/j.str.2016.02.013), [structural analysis and supplemental methods](https://pmc.ncbi.nlm.nih.gov/articles/PMC4866497/); [public multistate-design protocol capture](https://docs.rosettacommons.org/demos/latest/protocol_capture/multistate_apl/README).

The study compares computational Fc interface models with experimentally determined structures. These deposited examples have distinct design histories:

| Design | Crystal structure | Source context |
|---|---|---|
| 7.8 | [5DJZ](https://www.rcsb.org/structure/5DJZ) | Round 1; Fig. 3 |
| 11.2 | [5DJ0](https://www.rcsb.org/structure/5DJ0) | Round 1; Fig. 4 |
| 20.8 | [5DJY](https://www.rcsb.org/structure/5DJY) | Combined design; refinement section |
| 20.8.34 | [5DK0](https://www.rcsb.org/structure/5DK0) | Subsequent refinement; Fig. 5 |

These four examples are not the complete aggregate benchmark panel. The paper reports eleven designed heterodimer structures overall (Table S3), but sidechain recovery specifically uses nine structures. Recover exact source model/crystal membership and crystallization-specific edits for each metric; do not assign the same experimental comparison to every design or replace a source aggregate with this four-example subset.

| Computational/structural metric | Published result | Exact scope |
|---|---:|---|
| Interface RMSD range | 0.24–0.33 Å | Backbone heavy atoms of 60 interface residues; source model/crystal comparison set, not the four examples alone |
| Mean interface RMSD | 0.27 Å | Same structural comparison set |
| Mutated-sidechain χ1/χ2 recovery | 14 of 20 within 20° | Non-Ala/non-Gly mutations in nine crystal structures; both angles must match |

These values measure interface-model accuracy. They do not quantify antigen binding or manufacturing purity. A new Fc sequence requires a suitable experimental reference for a direct model/crystal RMSD comparison.

## Evaluation Criteria

| Criterion | Comparison requirement | Acceptance boundary |
|---|---|---|
| Interface RMSD | Match design/crystal pairs, 60-residue atom mapping, alignment and population. | Whole-Fc RMSD and model self-consistency are separate endpoints. |
| Sidechain recovery | Match the exact mutation subset, denominator and angle/symmetry convention. | Preserve the source 20° tolerance for both χ1 and χ2. |
| Assembly design | Evaluate AB against repacked/redocked AA and BB competitors. | Keep computational assembly preference separate from measured purity; reused templates are not blind tests. |
