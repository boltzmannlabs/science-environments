# Task 002 benchmark comparison: PD-L1 epitope-targeted scFv design

## 1. Scope and reference basis

This report evaluates only `task_002_pdl1_epitope_targeted_scfv_design`. The reference basis is the Germinal PD-L1/H5 study and its deposited H5–PD-L1 complex:

- Experimental structure: PDB 35TL.
- Electron-microscopy accession: EMDB EMD-77181.
- Declared PD-L1 hotspot set used for candidate evaluation: I37, Y39, E41, R96 and M98.
- Published H5 predicted-versus-experimental global Cα RMSD: 1.25 Å.
- Reported Germinal campaign yield: 470 designs passing the study's computational filters.
- Reported dataset-level CDR identity: approximately 40%.
- Reported interface-similarity criterion: iAlign IS ≤0.2.
- Reported confidence criteria: AF-M iPAE <0.35 and AF3 PAE <8 Å.

The published values remain in their original scope. Candidate-level values below are results from the retained RF-Antibody/Boltz-2 workflow and the open-source structural tools executed for this run.

## 2. Executed workflow

```text
Task 002 inputs and Germinal framework
        ↓
RF-Antibody / rfdiffusion_proteinmpnn generation
        ↓
20 generated candidates
        ↓
10 candidates selected for local structural evaluation
        ↓
Sequential open-source Boltz-2 complex prediction
        ↓
Confidence, contact, hotspot and clash analysis
        ↓
Post-hoc epitope engagement assessment and ranking
        ↓
5-candidate shortlist: rf1_d5, rf1_d2, rf1_d3, rf0_d5, rf0_d0 contrast
        ↓
Antibody_Prediction property annotations
        ↓
Open-source benchmark extension: Prodigy, FreeSASA, DockQ, Foldseek and IMGT CDR analysis
```

The direct epitope-conditioned `epitope_abgen` branch was submitted during workflow selection but did not provide a candidate output set. The executed candidate set therefore comes from RF-Antibody, with epitope engagement assessed from the predicted structures.

## 3. Reference structure metrics under the open-source protocol

The experimental 35TL complex and the local Boltz-2 H5 reconstruction were processed with the same chain convention: A = PD-L1, B = VH, C = VL. Contacts use all heavy atoms at ≤5.0 Å. Buried surface area uses the FreeSASA component equation documented in `benchmark_20261111_open_source/freesasa/reference.md`. Prodigy uses antibody chains B,C against antigen chain A.

| Metric | Experimental H5/PD-L1, 35TL | Boltz-2 H5 reconstruction | Interpretation |
|---|---:|---:|---|
| Interface atom contact pairs | 257 | 533 | The reconstruction forms a denser predicted interface than the experimental coordinates. |
| Interface residue pairs | 40 | 70 | The predicted pose expands the residue-level contact footprint. |
| Antibody interface residues | 17 | 26 | Higher predicted interface participation. |
| PD-L1 interface residues | 23 | 26 | Similar antigen-side footprint size, with different residue geometry. |
| Minimum heavy-atom distance | 2.67 Å | 2.04 Å | Both are sterically close; the predicted pose contains tighter contacts. |
| Declared hotspot coverage | 5/5 | 2/5 | The fixed-sequence Boltz-2 reconstruction does not reproduce the native hotspot pattern. |
| Hotspot contact pairs | 53 | 14 | Native hotspot engagement is not recovered quantitatively by this reconstruction. |
| FreeSASA buried surface area | 851.26 Å² | 1,094.25 Å² | The predicted complex buries more surface area than the experimental reference. |
| Prodigy intermolecular contacts | 55 | 89 | The predicted pose has more contacts under the Prodigy definition. |
| Prodigy estimated affinity | -8.6 kcal/mol | -11.8 kcal/mol | Model estimate only; it reflects the predicted geometry rather than an experimental measurement. |
| Prodigy estimated Kd | 4.6 × 10^-7 M | 2.2 × 10^-9 M | Same model-based interpretation. |
| DockQ total | — | 0.725 | Native-vs-predicted H5 validation over three interfaces; details are in `benchmark_20261111_open_source/dockq/reference.md`. |

The published 1.25 Å Germinal H5 RMSD and the local Boltz-2 reconstruction RMSD of 14.94 Å are reported separately from the table above because they arise from different model roles and alignment protocols.

## 4. Generated candidate results

| Candidate | Boltz-2 ipTM | ipDE | pLDDT | Hotspot coverage | Hotspot pairs | Interface atom pairs | Interface residue pairs | BSA (Å²) | Prodigy ΔG estimate (kcal/mol) | Prodigy Kd estimate |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| **rf1_d5** | **0.772** | **3.06** | **0.904** | **5/5** | 133 | 534 | 69 | 843.96 | -11.6 | 3.0 × 10^-9 M |
| **rf1_d2** | 0.714 | 3.87 | 0.887 | **5/5** | **185** | 496 | 56 | 779.71 | -10.7 | 1.3 × 10^-8 M |
| **rf1_d3** | 0.680 | 4.52 | 0.876 | **5/5** | 148 | 439 | 64 | 884.36 | -11.3 | 5.0 × 10^-9 M |
| **rf0_d5** | 0.551 | 5.84 | 0.866 | **5/5** | 99 | 469 | 68 | **1,014.89** | **-12.5** | **6.8 × 10^-10 M** |
| **rf0_d0** (contrast) | **0.813** | **2.04** | 0.886 | 0/5 | 0 | 458 | 67 | 962.35 | -11.8 | 2.0 × 10^-9 M |

## 5. Reference-to-candidate interpretation

### Epitope engagement

Four shortlisted candidates contact all five declared PD-L1 hotspots. `rf1_d5` provides the strongest combined structural-confidence profile among the epitope-engaged designs: ipTM 0.772, ipDE 3.06, pLDDT 0.904 and full hotspot coverage. `rf1_d2` has the largest number of counted hotspot contact pairs, while `rf0_d5` has the largest buried surface area and the most favorable Prodigy estimate.

`rf0_d0` is retained as a contrast control. Its ipTM and Prodigy values are strong, but it does not contact any of the declared hotspots. It is therefore not ranked as a successful epitope-targeted design.

### Interface geometry

The native H5 complex contains 257 heavy-atom contact pairs and 851.26 Å² of buried surface area under the common open-source protocol. The four epitope-engaged candidates span 439–534 atom contact pairs and 779.71–1,014.89 Å² of buried surface area. These values indicate that the generated poses form substantial interfaces, but contact density and buried area are geometric descriptors rather than direct evidence of affinity or functional activity.

### Novelty

The generated shortlist has CDR3-H identity of 6.9–27.6% relative to H5, compared with the study's approximately 40% dataset-level CDR-identity statistic. Full VH/VL identity remains approximately 76–80% because the retained framework context is shared. The candidate set therefore combines framework continuity with substantial CDR3-H sequence variation.

### Reference reconstruction quality

DockQ gave the local Boltz-2 H5 reconstruction a total score of 0.725 across three interfaces. The reconstruction nevertheless differs from the experimental reference in hotspot coverage, interface footprint and RMSD. This reference validation is useful for interpreting model behavior; it is not a replacement for the Germinal generator benchmark.

## 6. Published criteria and executed evidence

| Published criterion | Published reference | Evidence generated in this run | Reporting treatment |
|---|---|---|---|
| H5 predicted-versus-experimental RMSD | 1.25 Å | 14.94 Å for the local Boltz-2 H5 reconstruction | Reported as a method-specific cross-check; not used as a threshold for the novel candidates. |
| PD-L1 campaign yield | 470 designs passing Germinal filters | 20 generated, 10 structurally evaluated, 5 shortlisted | Populations are reported separately because they are not the same campaign. |
| CDR identity | Approximately 40% dataset-level value | 6.9–27.6% CDR3-H identity to H5 | Candidate-level sequence comparison; different population and scope. |
| iAlign interface similarity | IS ≤0.2 | Foldseek structural similarity and DockQ reference validation | Supporting structural analyses are kept distinct from the iAlign definition. |
| AF-M iPAE / AF3 PAE | iPAE <0.35; PAE <8 Å | Boltz-2 ipTM/ipDE and DockQ were measured | Predictor-specific confidence quantities remain separate. |

## 7. Overall result

The executed RF-Antibody workflow produced a structurally evaluable Task 002 shortlist. Four of five shortlisted candidates engage all five declared PD-L1 hotspots, and `rf1_d5` is the strongest balanced candidate by predicted interface confidence, pLDDT, epitope coverage and interface geometry. `rf0_d5` is a useful high-interface-area alternative, while `rf0_d0` is an informative off-epitope contrast rather than a targeted hit.

The benchmark package contains matched reference and candidate analyses for Boltz-2-derived geometry, Prodigy, FreeSASA, DockQ reference validation, Foldseek supplementary similarity and IMGT CDR comparison. Germinal-specific criteria are retained in their original definitions and are not relabeled using substitute metrics.

## 8. Evidence index

- Reference metrics: `benchmark_20261111_open_source/reference_metrics/reference_metrics.json`
- Candidate metrics: `benchmark_20261111_open_source/candidate_metrics.csv`
- Prodigy reference basis: `benchmark_20261111_open_source/prodigy/reference.md`
- FreeSASA reference basis: `benchmark_20261111_open_source/freesasa/reference.md`
- DockQ reference basis: `benchmark_20261111_open_source/dockq/reference.md`
- Foldseek reference basis: `benchmark_20261111_open_source/foldseek/reference.md`
- Boltz-2 reference basis: `benchmark_20261111_open_source/boltz2/reference.md`
- AbNumber/ANARCI reference basis: `benchmark_20261111_open_source/abnumber/reference.md`
- Experimental structure: `evidence/reference/35TL.pdb`
- H5 predicted structure: `evidence/reference/task002_h5_pdl1_model_0.pdb`
