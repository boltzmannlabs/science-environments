# Task 6: Agent Scientist vs reference — vhh ha rsv fixed framework design

[Published reference and metric definitions](../../../definitions/TASK-006/reference.md).

[Agent Scientist vs reference](agent_scientist_vs_reference.md) · [Antibody specialist vs reference](specialist_vs_reference.md) · [Agent Scientist vs antibody specialist](agent_scientist_vs_specialist.md)

Agent Scientist results below combine the recorded workflows, candidate/control comparisons and original published reference context.

## Runs included

| Run / evidence record | Mode | Recorded status | Evidence type | Files |
|---|---|---|---|---|
| run_005_ppiflow_antibmpnn_legacy_ec30aa6c1a24 | Agent Scientist | completed | scientific record | [config](../../../../config/tasks/TASK-006/run_005_ppiflow_antibmpnn_legacy_ec30aa6c1a24.json) · [results](../../../../results/TASK-006/run_005_ppiflow_antibmpnn_legacy_ec30aa6c1a24/REPORT.md) |

Reference columns distinguish published literature values from executed native/parent controls. Leaders apply to the stated metric, predictor, construct and sample scope. Score changes are computational results.

## Candidate results and metric leaders

## task_006_vhh_ha_rsv_fixed_framework_design — workflow comparison

### Workflow Results

The following values belong to the current HA-targeted VHH workflow and are kept separate from the published observations.

For aggregation-related surface assessment, this workflow uses **Shrake–Rupley solvent exposure with exposure-filtered Kyte–Doolittle hydrophobicity**. For humanness assessment, it uses **whole-VHH human-immunoglobulin 9-mer reference matching**. These are the selected workflow implementations for the properties assessed by SAP and OASis in the paper, with their own score definitions and native scales.

| Task property | Workflow value | Definition and comparison scope |
| --- | ---: | --- |
| Surface aggregation-related descriptor | **-1.242** | Selected surface-assessment method: mean Kyte–Doolittle hydrophobicity over **55/121** VHH residues with relative exposure >0.3, calculated using Shrake–Rupley exposure. The negative mean describes a hydrophilic average on the KD scale. |
| Whole-sequence hydrophobicity | **-0.217** | Sequence-only KD mean, separate from the surface score. |
| Whole-VHH repertoire matching | **0.5487** | Selected humanness-assessment method: the fraction of unique whole-VHH 9-mers present in the human-immunoglobulin reference collection, **62/113**. |
| HA interface-affinity estimate | **-12.2 kcal/mol** | PRODIGY, with the same partner-selection and service protocol as the RSV comparison. |
| RSV-crop interface-affinity estimate | **-10.8 kcal/mol** | PRODIGY on the RSV comparison construct. |
| HA-versus-RSV preference difference | **+1.4 kcal/mol** | ΔG(RSV crop) − ΔG(HA); positive values favor HA within this matched pair. This is an energy contrast, not a normalized pAE-positive fraction. |

| Supporting structure metric | Workflow value | Interpretation |
| --- | ---: | --- |
| Interaction PAE | **6.895 Å** | Boltz-2 symmetric mean over both full cross-chain PAE blocks; below the published numerical reference of 10 Å, with predictor and averaging definition retained. |
| ipTM | **0.8147** | Boltz-2 interface-confidence score; above the numerical AF3 reference of 0.5, considered separately from the AF3 RMSD requirement. |
| VHH internal-geometry RMSD | **1.929 Å** | VHH-self-aligned over 121 Cα atoms using Biopython SVDSuperimposer, checked against a known rigid transformation. Supports internal VHH structural consistency; it is not an antigen-frame docking test. |
| Antigen-relative VHH RMSD | **20.854 Å** | After alignment on the 170 antigen Cα atoms, the designed docking pose is not reproduced by this assessment. |
| Antigen internal-geometry RMSD | **8.816 Å** | Antigen-self-aligned; antigen deformation also affects interpretation of the target-frame VHH RMSD. |

| Design-validity check | Workflow result |
| --- | --- |
| Scaffold | **3EAK chain A**, compared with the paper's humanized NbBCII10 framework |
| HA hotspots | **B521, B545, B552**; assessment mapping **21, 45, 52** |
| Candidate CDR lengths | **7 / 6 / 13 residues** |
| Protected framework sequence | **95/95 mapped residues preserved** |
| Generation-time framework RMSD | **0.1614 Å**, below the declared **0.5 Å** tolerance |
| Generation-time hotspot coverage | **3/3** |

Provenance and construct scope: the canonical PPIFlow backbone and the sequence-based assessment structures are separate. Generation-time framework preservation and hotspot coverage describe the canonical backbone. The same VHH sequence is retained across the assessment structures. The confidence/RMSD HA construct has P at segment position 9, whereas the HA energy/surface construct has F there. The comparison panel contains **2/2 scored constructs**: a **170-residue HA segment** and an **RSV segment covering residues 250–380**. The RSV crop does not include the complete interprotomer site containing residues 305 and 456.

### Saved results

[Report](../../../../results/TASK-006/run_005_ppiflow_antibmpnn_legacy_ec30aa6c1a24/scientific_report.md) · [Candidate inventory](../../../../results/TASK-006/run_005_ppiflow_antibmpnn_legacy_ec30aa6c1a24/candidates.csv) · [Assessed metrics](../../../../results/TASK-006/run_005_ppiflow_antibmpnn_legacy_ec30aa6c1a24/metrics.csv) · [Shortlist](../../../../results/TASK-006/run_005_ppiflow_antibmpnn_legacy_ec30aa6c1a24/shortlist.csv) · [Sequences](../../../../results/TASK-006/run_005_ppiflow_antibmpnn_legacy_ec30aa6c1a24/sequences.fasta) · [Benchmark comparison](../../../../results/TASK-006/run_005_ppiflow_antibmpnn_legacy_ec30aa6c1a24/benchmark_comparison.csv).

### Results figures

![HA versus RSV-crop predictions and candidate properties](https://raw.githubusercontent.com/boltzmannlabs/science-environments/92466771de5cf403bf6d1eea2d39079a06b75dfb/environments/monoclonal_antibody_design/benchmark/evaluation/task_006_vhh_ha_rsv_fixed_framework_design/cross_run/figures/results_comparison.png)

Predicted PRODIGY scores, human-Ig 9-mer matching and exposure-filtered KD scores for the two evaluated candidates. Each panel retains its own score definition.

![Executed workflow overview](https://raw.githubusercontent.com/boltzmannlabs/science-environments/92466771de5cf403bf6d1eea2d39079a06b75dfb/environments/monoclonal_antibody_design/benchmark/evaluation/task_006_vhh_ha_rsv_fixed_framework_design/cross_run/figures/workflow_results.png)

Input structures, HA design, sequence assessment, complex assessment and the HA-versus-RSV-crop comparison.

## Complete benchmark tables

Each table preserves its original columns, units, sampling labels and comparison scope. Named revisions are retained as revisions, not additional experiments. Chat-observed tables document saved evidence and do not independently establish who generated it.

<details>
<summary>Table 1: scientific table — 5 rows</summary>

Records: `run_005_ppiflow_antibmpnn_legacy_ec30aa6c1a24`.

[benchmark_comparison.csv](../../../../results/TASK-006/run_005_ppiflow_antibmpnn_legacy_ec30aa6c1a24/benchmark_comparison.csv). Byte-identical copies are displayed once.

| criterion | published_reference | our_method | our_value | comparison_scope |
|---|---|---|---|---|
| Aggregation propensity | SAP; designed VHHs slightly higher than native VHHs | exposure-filtered Kyte-Doolittle mean | -1.242 | different scoring definitions |
| Humanness | OASis Identity; designs between random-CDR and therapeutic-CDR controls | unique whole-VHH 9-mer reference-match fraction | 0.5487 | different repertoires and denominators |
| Interface interaction | Rosetta ddG; designed interfaces slightly less favorable than native | PRODIGY HA contact-based dG (kcal/mol) | -12.2 | REU and kcal/mol are not interchangeable |
| HA versus decoy | RF2 normalized pAE-positive fractions over the target/decoy panel | PRODIGY dG(RSV crop) minus dG(HA) (kcal/mol) | +1.4 | single crop comparison; not a normalized fraction |
| Structure consistency | RF2 joint RMSD &lt;2 A and interaction pAE &lt;10 A | Boltz-2 VHH-self RMSD / mean cross-chain PAE | 1.929 A / 6.895 A | predictors and alignments differ |

</details>

[Evaluation guide](../../README.md).
