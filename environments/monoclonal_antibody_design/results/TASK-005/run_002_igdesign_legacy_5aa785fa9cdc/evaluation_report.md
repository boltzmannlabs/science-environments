# Evaluation report — TASK-005 / run_002_igdesign_legacy_5aa785fa9cdc

- **Task ID:** `TASK-005` (`task_005_gal3bp_glycan_aware_interface_refinement`)
- **Run ID:** `run_002_igdesign_legacy_5aa785fa9cdc`
- **Machine-readable record:** [`evaluation.json`](evaluation.json)
- **Evaluation method:** `AI` (rubric-grounded AI scoring from archived repository evidence)
- **Evaluator:** `Nagajyothi12345`
- **Evaluation status:** `completed` — means all four stages were assessed from available repository evidence (no `null` stage scores), **even when the underlying scientific execution was `partial` or failed**. It does **not** imply that the underlying scientific run completed successfully.
- **Underlying run execution status:** `completed` (from [`provenance.json`](provenance.json); record kind: `scientific_execution_archive`)

## Score summary

| Stage | Classification | Label | Regression (0–10) | Score justification |
|---|---:|---|---:|---|
| `hypothesis_generation` | 1 | Valid | 9.0 | ipTM exceeds 0.32, occlusion below 245.3, comparators named |
| `workflow_planning` | 1 | Correct | 8.0 | gates: framework byte-identical, CDR-mask-only, no new Cys |
| `workflow_execution` | 1 | Successful | 8.0 | 97 retained; corrupted antigen caught by diffing, clean resubmit |
| `outcome` | 1 | Accepted | 7.5 | negative result evidenced; only 3 of 97 evaluated |

## Run context

**Record 2**  Completed alternate normal route · normal agent.
**Chat-to-result support**  Yes · record 6.

## 1. Hypothesis generation — Valid (`classification: 1`, `regression: 9.0/10`)

**Score justification:** ipTM exceeds 0.32, occlusion below 245.3, comparators named

**Evidence & limitations:** Cited: [task definition](../../../tasks/TASK-005-gal3bp-glycan-aware-interface-refinement/task.md), [benchmark definition](../../../benchmark/definitions/TASK-005/reference.md), [workflow record](../../../runs/TASK-005/run_002_igdesign_legacy_5aa785fa9cdc/workflow.md), [execution log (`agent_scientist_log.md`)](../../../runs/TASK-005/run_002_igdesign_legacy_5aa785fa9cdc/logs/agent_scientist_log.md), [scientific report](scientific_report.md). Limitations: All primary stage artifacts are present in the repository.

Local IgDesign antigen-conditioned CDR codesign on the same reference complex was expected to move the predicted ipTM and glycan-occlusion endpoints relative to the BDBV-43 reference and the AntiBMPNN route.

The hypothesis was that IgDesign LMDesign CDR redesign (heavy CDR1-3, antigen-conditioned) on the prepared BDBV-43/Gal-3BP reference complex would yield candidates whose AF2-Multimer rank-1 ipTM exceeds the reference 0.32 and whose simplified glycan occlusion is below the reference 245.3 A2, giving an independent engine comparison with run_001. The comparators were the matched reference predicted in-stack and run_001's three AntiBMPNN candidates; published Mut1 values stayed NEEDS_INPUT.

## 2. Workflow planning — Correct (`classification: 1`, `regression: 8.0/10`)

**Score justification:** gates: framework byte-identical, CDR-mask-only, no new Cys

**Evidence & limitations:** Cited: [run configuration](../../../config/tasks/TASK-005/run_002_igdesign_legacy_5aa785fa9cdc.json), [workflow record](../../../runs/TASK-005/run_002_igdesign_legacy_5aa785fa9cdc/workflow.md), [input manifest](../../../runs/TASK-005/run_002_igdesign_legacy_5aa785fa9cdc/input_manifest.json), [run code (`igdesign_gates.py`)](../../../runs/TASK-005/run_002_igdesign_legacy_5aa785fa9cdc/code/igdesign_gates.py), [execution log (`agent_scientist_log.md`)](../../../runs/TASK-005/run_002_igdesign_legacy_5aa785fa9cdc/logs/agent_scientist_log.md). Limitations: All primary stage artifacts are present in the repository.

The workflow was local IgDesign generation, CDR/framework/sequence gates, CE-loss selection of three candidates, and a matched AF2-Multimer, Prodigy, interface-chemistry, glycan and persistence evaluation identical to run_001.

Stage 1 ran local IgDesign from the reference-complex context for 100 samples. Stage 2 applied CDR, framework and sequence checks (framework byte-identical, edits CDR-mask-only, no new Cys) and retained 97 unique candidates. Stage 3 selected the top three by CE loss (G3I-01, 02, 03) and ran matched AF2-Multimer on Boltzmann, sequence-echo verification of VH, VL and antigen, Prodigy scoring, interface chemistry, the simplified glycan analysis and five-model interface persistence, using the same glycan and ensemble definitions as run_001. Stage 4 wrote candidates.csv (97), designed_sequences.fasta (97), shortlist.csv, metrics, three rank-1 structures, raw chemistry/persistence/glycan/Prodigy outputs and benchmark_comparison.csv.

## 3. Workflow execution — Successful (`classification: 1`, `regression: 8.0/10`)

**Score justification:** 97 retained; corrupted antigen caught by diffing, clean resubmit

**Evidence & limitations:** Cited: [provenance record](provenance.json), [execution log (`agent_scientist_log.md`)](../../../runs/TASK-005/run_002_igdesign_legacy_5aa785fa9cdc/logs/agent_scientist_log.md), [execution log (`execution_summary.md`)](../../../runs/TASK-005/run_002_igdesign_legacy_5aa785fa9cdc/logs/execution_summary.md), [run code (`igdesign_gates.py`)](../../../runs/TASK-005/run_002_igdesign_legacy_5aa785fa9cdc/code/igdesign_gates.py), [result package report](REPORT.md). Limitations: All primary stage artifacts are present in the repository.

IgDesign generated 100 samples, gates retained 97 unique (3 rejected for new Cys), and the three CE-loss-selected candidates all scored ipTM 0.29 with Prodigy -9.1/-8.4/-9.2 kcal/mol after one voided and resubmitted Multimer job.

Generation gave 100 samples with framework byte-identical and CDR-mask-only edits; 3 were rejected for new Cys, leaving 97 unique candidates. G3I-01, G3I-02 and G3I-03 scored rank-1 ipTM 0.29 each (0.27 to 0.29 across all 15 models, reference band 0.26 to 0.32), Prodigy -9.1, -8.4 and -9.2 kcal/mol against the reference -9.2, simplified occlusion 217.1, 220.6 and 213.3 A2, 0 glycan clashes, persistence 0/18, 0/22 and 0/19, and interface RMSD 5.78 to 51.39 A; G3I-01 had 10 hydrogen bonds against 9 for the reference. One Multimer submission was voided before download because the antigen was corrupted in transcription (caught by diffing against the payload file), and a clean resubmit succeeded, logged in job_registry.json. Sequence echo was exact for all three candidates.

## 4. Outcome — Accepted (`classification: 1`, `regression: 7.5/10`)

**Score justification:** negative result evidenced; only 3 of 97 evaluated

**Evidence & limitations:** Cited: [result package report](REPORT.md), [scientific report](scientific_report.md), [provenance record](provenance.json), [shortlist](shortlist.csv), [candidates table](candidates.csv), [metrics table](metrics.csv), [benchmark comparison (`agent_scientist_vs_reference.md`)](../../../benchmark/evaluation/TASK-005/comparisons/agent_scientist_vs_reference.md). Limitations: All primary stage artifacts are present in the repository.

The IgDesign route closed as a negative result: all three candidates at ipTM 0.29 below the reference 0.32 and Prodigy at best tying -9.2, agreeing with the AntiBMPNN lane that CDR redesign does not move the predicted band.

The recorded values were rank-1 ipTM 0.29 on all three candidates against the reference 0.32, Prodigy -9.1, -8.4 and -9.2 (G3I-03 ties the reference) and the lowest modeled occlusion 213.3 A2 for G3I-03, with 0 interface pairs persisting in at least three of five models and interface RMSD spanning 5.78 to 51.39 A. The run_006 chat noted that two independent design engines reaching the same conclusion strengthens the negative result: AFM does not confidently model this antibody-Gal-3BP interface and gated CDR redesign does not move the predicted band. Not established: any improvement over the reference, any reproduction of Mut1 (NEEDS_INPUT; all benchmark rows not_comparable), and affinity; the 97-candidate library was retained but only 3 were evaluated.

## Supporting repository evidence

- [Task definition](../../../tasks/TASK-005-gal3bp-glycan-aware-interface-refinement/task.md)
- [Benchmark definition](../../../benchmark/definitions/TASK-005/reference.md)
- [Run configuration](../../../config/tasks/TASK-005/run_002_igdesign_legacy_5aa785fa9cdc.json)
- [Workflow record](../../../runs/TASK-005/run_002_igdesign_legacy_5aa785fa9cdc/workflow.md)
- [Input manifest](../../../runs/TASK-005/run_002_igdesign_legacy_5aa785fa9cdc/input_manifest.json)
- [Execution log (`agent_scientist_log.md`)](../../../runs/TASK-005/run_002_igdesign_legacy_5aa785fa9cdc/logs/agent_scientist_log.md)
- [Execution log (`execution_summary.md`)](../../../runs/TASK-005/run_002_igdesign_legacy_5aa785fa9cdc/logs/execution_summary.md)
- [Run code (`igdesign_gates.py`)](../../../runs/TASK-005/run_002_igdesign_legacy_5aa785fa9cdc/code/igdesign_gates.py)
- [Run code (`igdesign_preflight.py`)](../../../runs/TASK-005/run_002_igdesign_legacy_5aa785fa9cdc/code/igdesign_preflight.py)
- [Run code (`prep_igdesign_input.py`)](../../../runs/TASK-005/run_002_igdesign_legacy_5aa785fa9cdc/code/prep_igdesign_input.py)
- [Run code (`recovered/igdesign_gates.py`)](../../../runs/TASK-005/run_002_igdesign_legacy_5aa785fa9cdc/code/recovered/igdesign_gates.py)
- [Run code (`recovered/igdesign_preflight.py`)](../../../runs/TASK-005/run_002_igdesign_legacy_5aa785fa9cdc/code/recovered/igdesign_preflight.py)
- [Run code (`recovered/prep_igdesign_input.py`)](../../../runs/TASK-005/run_002_igdesign_legacy_5aa785fa9cdc/code/recovered/prep_igdesign_input.py)
- [Result package report](REPORT.md)
- [Scientific report](scientific_report.md)
- [Provenance record](provenance.json)
- [Shortlist](shortlist.csv)
- [Candidates table](candidates.csv)
- [Metrics table](metrics.csv)
- [Benchmark comparison](benchmark_comparison.csv)
- [Archived run metadata](run.json)
- [Task benchmark comparison (`agent_scientist_vs_reference.md`)](../../../benchmark/evaluation/TASK-005/comparisons/agent_scientist_vs_reference.md)
- [Task benchmark comparison (`agent_scientist_vs_specialist.md`)](../../../benchmark/evaluation/TASK-005/comparisons/agent_scientist_vs_specialist.md)
- [Task benchmark comparison (`specialist_vs_reference.md`)](../../../benchmark/evaluation/TASK-005/comparisons/specialist_vs_reference.md)
