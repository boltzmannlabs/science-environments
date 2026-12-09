# Benchmark: Fc Heterodimer Design and Structural Agreement

**Task ID:** `task_005_fc_heterodimer_design`

**Task:** [IgG Fc heterodimer design](../../../tasks/task_005_fc_heterodimer_design/task.md)

## Published Results

**Source:** Leaver-Fay et al., [Computationally Designed Bispecific Antibodies Using Negative State Repertoires](https://doi.org/10.1016/j.str.2016.02.013), [structural analysis and supplemental methods](https://pmc.ncbi.nlm.nih.gov/articles/PMC4866497/); [public multistate-design protocol capture](https://docs.rosettacommons.org/demos/latest/protocol_capture/multistate_apl/README).

The study compares computational Fc interface models with experimentally determined structures.

| Computational/structural metric | Published result | Exact scope |
|---|---:|---|
| Interface RMSD range | 0.24–0.33 Å | Backbone heavy atoms of 60 interface residues; source model/crystal comparison set |
| Mean interface RMSD | 0.27 Å | Same structural comparison set |
| Mutated-sidechain χ1/χ2 recovery | 14 of 20 within 20° | Non-Ala/non-Gly mutations in nine crystal structures; both angles must match |

These values measure interface-model accuracy. They do not quantify antigen binding or manufacturing purity. A new Fc sequence requires a suitable experimental reference for a direct model/crystal RMSD comparison.

## Evaluation Criteria

| Criterion | Comparison requirement | Acceptance boundary |
|---|---|---|
| Interface RMSD | Match design/crystal pairs, 60-residue atom mapping, alignment and population. | Whole-Fc RMSD and model self-consistency are separate endpoints. |
| Sidechain recovery | Match the exact mutation subset, denominator and angle/symmetry convention. | Preserve the source 20° tolerance for both χ1 and χ2. |
| Assembly design | Evaluate AB against repacked/redocked AA and BB competitors. | Keep computational assembly preference separate from measured purity; reused templates are not blind tests. |
