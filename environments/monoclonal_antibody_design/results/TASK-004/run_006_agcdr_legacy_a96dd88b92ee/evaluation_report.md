# Evaluation report — TASK-004 / run_006_agcdr_legacy_a96dd88b92ee

- **Task ID:** `TASK-004` (`task_004_lcat_reference_fab_cdrh3_reconstruction`)
- **Run ID:** `run_006_agcdr_legacy_a96dd88b92ee`
- **Machine-readable record:** [`evaluation.json`](evaluation.json)
- **Evaluation method:** `AI` (rubric-grounded AI scoring from archived repository evidence)
- **Evaluator:** `Nagajyothi12345`
- **Evaluation status:** `completed` — means all four stages were assessed from available repository evidence (no `null` stage scores), **even when the underlying scientific execution was `partial` or failed**. It does **not** imply that the underlying scientific run completed successfully.
- **Underlying run execution status:** `partial` (from [`provenance.json`](provenance.json); record kind: `scientific_execution_archive`)

## Score summary

| Stage | Classification | Label | Regression (0–10) | Score justification |
|---|---:|---|---:|---|
| `hypothesis_generation` | 1 | Valid | 8.0 | Verbatim pilot question with unmasked-precedent comparator |
| `workflow_planning` | 1 | Correct | 8.0 | Bounded one-job pilot with verdict and hashing rules |
| `workflow_execution` | 1 | Successful | 8.5 | Clean negative fully characterized; outputs and manifest retained |
| `outcome` | 1 | Accepted | 8.5 | Terminal negative evidenced and retained as valid finding |

## Run context

**Record 6**  Negative tool pilot · specialist.
**Chat-to-result support**  Partial.

## 1. Hypothesis generation — Valid (`classification: 1`, `regression: 8.0/10`)

**Score justification:** Verbatim pilot question with unmasked-precedent comparator

**Evidence & limitations:** Cited: [task definition](../../../tasks/TASK-004-lcat-reference-fab-cdrh3-reconstruction/task.md), [benchmark definition](../../../benchmark/definitions/TASK-004/reference.md), [scientific report](scientific_report.md). Limitations: no `workflow.md` retained; no execution logs retained; hypothesis evidence is limited to archived configuration/code/report metadata.

The pilot asked whether the Boltzmann agcdr_diff service could fill a 19-residue internal CDR-H3 gap on the masked 5BV7 input.

The pilot question, recorded verbatim in pilot_verdict.json, was whether agcdr_diff reconstructs a missing CDR-H3 from a gapped input when the 19-residue H3 window (chain C IMGT 105-117) is removed from the VH and the remaining structure is supplied. The hypothesis was that the antigen-conditioned CDR diffusion would generate the missing loop; the comparator was the 2026-11-20 unmasked precedent, in which agcdr_diff returned the input sequences unchanged (AAR 1.0 passthrough). The route was WF-B in the epitope_abgen-excluded continuation that also produced run_007.

## 2. Workflow planning — Correct (`classification: 1`, `regression: 8.0/10`)

**Score justification:** Bounded one-job pilot with verdict and hashing rules

**Evidence & limitations:** Cited: [run configuration](../../../config/tasks/TASK-004/run_006_agcdr_legacy_a96dd88b92ee.json), [input manifest](../../../runs/TASK-004/run_006_agcdr_legacy_a96dd88b92ee/input_manifest.json). Limitations: no `workflow.md` retained; no `runs/.../code/` scripts retained.

The plan was a bounded one-job tool pilot with an explicit verdict JSON rather than a full workflow.

The pilot submitted one agcdr_diff job on the gapped masked input, kept the output manifest (v2, 14 files) with hashes, and recorded the observed behaviour in pilot_verdict.json: renumbering, gap handling, redesigned regions, sequence passthrough, coordinate movement and the tool's own CDR RMSD. No AntiBMPNN realization or endpoint evaluation was planned unless the gap was filled; the result was written as a one-line negative finding in scientific_report.json and archived in the results folder with provenance.

## 3. Workflow execution — Successful (`classification: 1`, `regression: 8.5/10`)

**Score justification:** Clean negative fully characterized; outputs and manifest retained

**Evidence & limitations:** Cited: [provenance record](provenance.json), [result package report](REPORT.md). Limitations: no execution logs retained in `runs/.../logs/`; underlying run `execution_status` is `partial` in `provenance.json`.

The agcdr_diff job succeeded at service level in 83 s but renumbered the gapped VH contiguously and generated no H3 in any of its 8 outputs.

Job 6b056214c45f4015f0eb3825 (agcdr_diff, state succeeded, runtime 83 s) renumbered all chains sequentially (VH A 1-107, VL B 108-216, antigen C 217-593), discarding the IMGT numbering and the mask jump, so the output VH length of 107 equalled the masked length (126 minus 19) with no residues between the former anchors. The service redesigned only the CDRs present (VH CDR1/CDR2 at compact 25-32 and 50-57, 16 residues, plus VL CDR1/L2/L3, 19 residues), left the antigen untouched, and returned sequences identical to the masked input in all 8 samples; CDR backbone coordinates moved 18.8 to 34.3 A in the service frame and the tool's own CDR RMSD was 16.8 to 22.3 A. The 8 samples and the out_manifest v2 (14 files) were retained.

## 4. Outcome — Accepted (`classification: 1`, `regression: 8.5/10`)

**Score justification:** Terminal negative evidenced and retained as valid finding

**Evidence & limitations:** Cited: [result package report](REPORT.md), [scientific report](scientific_report.md), [provenance record](provenance.json), [benchmark comparison (`agent_scientist_vs_reference.md`)](../../../benchmark/evaluation/TASK-004/comparisons/agent_scientist_vs_reference.md). Limitations: no structured candidate/metric CSV tables (`shortlist.csv`, `candidates.csv`, `metrics.csv`) retained in this run directory.

The pilot closed as a terminal negative: agcdr_diff does not reconstruct a missing CDR-H3 from a gapped input, so the WF-B hypothesis was rejected and 0 H3 candidates were generated.

The verdict was NEGATIVE for the WF-B hypothesis: the service discards the gap, renumbers and redesigns only the CDRs that are present, so no CDR-H3 was generated in any of the 8 outputs and the sequences were passthrough. The negative was retained as a valid input-compatibility finding in the later benchmark recovery (BM04-02) and agcdr was excluded as a generation arm because it never redesigns H3. The results folder holds the negative scientific_report.json, provenance.json, raw pilot_verdict.json and out_manifest.json, with status partial; chat-to-result support is partial. Not established: any agcdr-generated H3 under any input format, and any endpoint values for this route.

## Supporting repository evidence

- [Task definition](../../../tasks/TASK-004-lcat-reference-fab-cdrh3-reconstruction/task.md)
- [Benchmark definition](../../../benchmark/definitions/TASK-004/reference.md)
- [Run configuration](../../../config/tasks/TASK-004/run_006_agcdr_legacy_a96dd88b92ee.json)
- [Input manifest](../../../runs/TASK-004/run_006_agcdr_legacy_a96dd88b92ee/input_manifest.json)
- [Result package report](REPORT.md)
- [Scientific report](scientific_report.md)
- [Provenance record](provenance.json)
- [Task benchmark comparison (`agent_scientist_vs_reference.md`)](../../../benchmark/evaluation/TASK-004/comparisons/agent_scientist_vs_reference.md)
- [Task benchmark comparison (`agent_scientist_vs_specialist.md`)](../../../benchmark/evaluation/TASK-004/comparisons/agent_scientist_vs_specialist.md)
- [Task benchmark comparison (`specialist_vs_reference.md`)](../../../benchmark/evaluation/TASK-004/comparisons/specialist_vs_reference.md)
