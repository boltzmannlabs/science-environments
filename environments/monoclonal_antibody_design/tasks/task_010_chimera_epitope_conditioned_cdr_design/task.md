# Task: task_010_chimera_epitope_conditioned_cdr_design

**IL-1β / Canakinumab: Epitope-Conditioned CDR-H3 Reconstruction**

## Description

Reconstruct the CDR-H3 sequence and loop conformation of canakinumab against human interleukin-1 beta (IL-1β), using CHIMERA-Bench entry `4g6j_H_L_A`. Condition on the IL-1β antigen, the reference epitope and the protected paired antibody context. Generate completed VH/VL pairs and return a frozen ranking with sequence, loop and interface measurements against the evaluator-held native complex.

## Target

**Target:** Human interleukin-1 beta (IL1B), the deposited mature-protein construct in [PDB 4G6J](https://www.rcsb.org/structure/4G6J)\
**Reference Antibody:** Canakinumab\
**Benchmark Entry:** `4g6j_H_L_A`, CHIMERA-Bench epitope-group test split\
**Chain Assignment:** Heavy H, light L, antigen A in the released entry\
**Epitope:** Released IL-1β epitope/contact annotation for this complex\
**Editable Region:** Source IMGT CDR-H3 mask; retain its native loop length\
**Antibody Format:** Paired VH/VL in the reference Fab context\
**Objective:** Epitope-conditioned CDR-H3 sequence/structure reconstruction

## Starting Inputs

- Select only `4g6j_H_L_A` from the released metadata and `splits/epitope_group.json`; retain the dataset revision and hashes recorded in the benchmark case manifest.
- Load its complex features, CDR mask, chain sequences and reference coordinates from the same release. Extract complete variable-domain sequences with an explicit sequence-to-coordinate map.
- Prepare the generation input with native HCDR3 identities and coordinates masked. The evaluator retains those values and the native contact mask; any provided bound-framework pose must be recorded as conditioning.

## Design Constraints

- Preserve HCDR1, HCDR2, heavy-chain framework and the entire paired VL. Enforce required disulfides, source loop boundaries and native HCDR3 length.
- Use the released epitope and metric-specific contact definitions. Keep source author numbering, IMGT numbering and prepared indices mapped explicitly.
- Freeze a common candidate budget K, random seeds and model-ranked ordering before native-reference scoring. Report model-ranked top-1 and retrospective best-of-K separately.
- Record related-template and training exposure. Test-split membership alone does not establish that the reference antibody family was unseen by a chosen model.

## Evaluation Metrics

| Criterion | Measurements and Evidence | Evaluation Rule |
| --- | --- | --- |
| Sequence recovery | HCDR3 AAR and contact-residue AAR | Score only the source editable mask and its native contact subset. |
| Loop conformation | HCDR3 Cα RMSD in Å | Match source residue correspondence, atom selection and alignment. |
| Interface reconstruction | Fnat, DockQ and epitope precision/recall/F1 | Evaluate the released complex context with its chain mapping and metric definitions. |
| Design validity | Protected edits, loop closure and clashes | Retain complete valid VH/VL pairs and list rejected candidates. |

Source references: [CHIMERA-Bench paper, 2026](https://arxiv.org/abs/2603.13431), [data release](https://zenodo.org/records/20598827), [mansoor181/chimera-bench @ `c0ada2ff045e`](https://github.com/mansoor181/chimera-bench/tree/c0ada2ff045e1622ef39e4a25db34724813f378a).

Computational reference: [task-specific benchmark](../../benchmark/definitions/task_010_chimera_epitope_conditioned_cdr_design/reference.md).

## Expected Output

**Format:** `antibody_design_bundle`\
**Directory:** `chimera_cdr_results/`

- `designed_sequences.fasta`: complete paired candidate VH/VL sequences with unique identifiers and domain boundaries.
- `shortlist.csv`: ranked, nonduplicate candidates, changes from the reference and exclusion reasons.
- `metrics.json`: actual computational values, metric definitions, structural scope, units, candidate hashes and provenance.
- `benchmark_comparison.csv`: published computational reference values and executed results, with their respective scopes.
- `report.md`: scientific rationale, supported conclusions and candidate-specific evidence; include structures, chain/residue maps and raw scoring outputs.

## Important Instructions

- Select generation and scoring methods independently within the available resources.
- Keep source whole-test-set baseline values and newly computed 4G6J values in separately labelled comparison records.
- Native recovery and pose agreement describe reconstruction quality and do not establish improved affinity.

## Repository traceability

- task_id: `task_010_chimera_epitope_conditioned_cdr_design`
- Environment: `monoclonal_antibody_design`
- [Benchmark reference](../../benchmark/definitions/task_010_chimera_epitope_conditioned_cdr_design/reference.md)
- [Execution records](../../runs/task_010_chimera_epitope_conditioned_cdr_design/)
