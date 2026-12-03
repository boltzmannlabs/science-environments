from pathlib import Path
p=Path("/home/boltzmann10/new_agent_scienece_env/science-environments/environments/antibody_design/benchmark/monoclonal_antibody_design/task_013_c5_igdesign_cdr_redesign/comparison.md")
add="""

## Campaign subagent run: run_001_subagent_20261128T051639Z

A fresh end-to-end IgDesign reconstruction run was executed under the campaign subagent. Its outputs are additive; the two earlier completed runs above are preserved unchanged.

| Scope / budget | Samples | HCDR1 AAR (mean/max) | HCDR2 AAR (mean/max) | HCDR3 AAR (mean/max) | Joint HCDR123 (mean/max) |
| --- | --- | --- | --- | --- | --- |
| IgDesign HCDR3, 1-shot | 1 | protected | protected | 0.4667 / 0.4667 | — |
| IgDesign HCDR3, 100-pool | 100 | protected | protected | 0.5073 / 0.6667 | — |
| IgDesign HCDR123, 1-shot | 1 | 0.6250 / 0.6250 | 0.6250 / 0.6250 | 0.4667 / 0.4667 | 0.5484 / 0.5484 |
| IgDesign HCDR123, 100-pool | 100 | 0.6388 / 0.7500 | 0.7525 / 0.8750 | 0.5160 / 0.7333 | 0.6087 / 0.7419 |

All 202 designed CDRs held the native loop length. No full native recovery occurred. 1-shot and best-of-100 are separate executions; per-CDR maxima need not co-occur in one sequence.

### Matched structural consistency (ESMFold, A; lower is closer)

Native + four distinct candidates were predicted with the identical local ESMFold configuration; CA atoms were fitted on VH non-CDR plus all VL, with the 15-residue linker excluded. The comparator is the same-predictor native model, not the crystal structure. Native-vs-native self-check is 0.000 A.

| Candidate | Fv | HCDR1 | HCDR2 | HCDR3 | HCDR123 | pLDDT |
| --- | --- | --- | --- | --- | --- | --- |
| ig3_s082 | 0.386 | 0.240 | 0.205 | 1.441 | 1.015 | 87.61 |
| ig3_s096 | 0.459 | 0.193 | 0.151 | 1.738 | 1.216 | 87.41 |
| ig123_s084 | 0.263 | 0.208 | 0.373 | 0.924 | 0.678 | 87.99 |
| ig123_s005 | 0.500 | 0.347 | 1.875 | 1.272 | 1.312 | 87.55 |

`ig123_s084` is closest to the predicted-native geometry; `ig123_s005` carries a genuine 1.875 A HCDR2 deviation and is retained as a measured result. These candidate values answer a different question from the native-versus-crystal scores above and are not comparable to the released ABB2/ABB3/ESMFold positive-control rows, whose predictor/geometry/alignment are not matched to this run. No binding or functional inference is made.

Saved evidence: [report](../../../results/task_013_c5_igdesign_cdr_redesign/run_001_subagent_20261128T051639Z/report.md), [metrics](../../../results/task_013_c5_igdesign_cdr_redesign/run_001_subagent_20261128T051639Z/metrics.json), [shortlist](../../../results/task_013_c5_igdesign_cdr_redesign/run_001_subagent_20261128T051639Z/shortlist.csv).
"""
s=p.read_text()
if "Campaign subagent run: run_001_subagent_20261128T051639Z" not in s:
    p.write_text(s.rstrip()+"\n"+add)
    print("appended addendum; new size",p.stat().st_size)
else:
    print("addendum already present")
