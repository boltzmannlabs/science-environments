# Evaluation report — TASK-018 / run_001_iggm_20261128_052016_87d8b1

- **Task ID:** `TASK-018` (`task_018_iggm_paired_cdr_sequence_structure_codesign`)
- **Run ID:** `run_001_iggm_20261128_052016_87d8b1`
- **Machine-readable record:** [`evaluation.json`](evaluation.json)
- **Evaluation method:** `AI` (rubric-grounded AI scoring from archived repository evidence)
- **Evaluator:** `Nagajyothi12345`
- **Evaluation status:** `completed` — means all four stages were assessed from available repository evidence (no `null` stage scores), **even when the underlying scientific execution was `partial` or failed**. It does **not** imply that the underlying scientific run completed successfully.
- **Underlying run execution status:** `completed` (from [`provenance.json`](provenance.json); record kind: `scientific_execution_archive`)

## Score summary

| Stage | Classification | Label | Regression (0–10) | Score justification |
|---|---:|---|---:|---|
| `hypothesis_generation` | 1 | Valid | 9.0 | native loops and lengths specified; native and scrambled controls |
| `workflow_planning` | 1 | Correct | 9.0 | shortlist_rule.json frozen pre-unblinding; six endpoints; explicit tie-break |
| `workflow_execution` | 1 | Successful | 8.0 | OOM retry, ledger rebuilt via replace-stage; models registered, not rerun |
| `outcome` | 1 | Accepted | 8.0 | negative result fully evidenced; all ten failed E6; controls behaved |

## Run context

**Record 1**  Completed specialist workflow with negative result · specialist.
**Verified session**  `task18_subagent` · `20261128_052016_87d8b1`.
**Chat-to-result support**  Yes · record 2.

## 1. Hypothesis generation — Valid (`classification: 1`, `regression: 9.0/10`)

**Score justification:** native loops and lengths specified; native and scrambled controls

**Evidence & limitations:** Cited: [task definition](../../../tasks/TASK-018-iggm-paired-cdr-sequence-structure-codesign/task.md), [benchmark definition](../../../benchmark/definitions/TASK-018/reference.md), [workflow record](../../../runs/TASK-018/run_001_iggm_20261128_052016_87d8b1/workflow.md), [execution log (`agent_scientist_log.md`)](../../../runs/TASK-018/run_001_iggm_20261128_052016_87d8b1/logs/agent_scientist_log.md), [scientific report](scientific_report.md). Limitations: All primary stage artifacts are present in the repository.

IgGM six-CDR sequence/structure co-design on the SNS-101 Fab framework, conditioned only on the VISTA antigen and a masked paired VH/VL, would reconstruct the native IMGT loops H1 `SGFTFD`, H2 `EWVSYISSDADTI`, H3 `CAREAGGVLGRVDFQHW`, L1 `SQDI`, L2 `PKLLIYD` and L3 `FTISSLQPE` at their native lengths with high per-loop recovery and low backbone deviation.

The reference was PDB 8TBQ (human VISTA ectodomain in complex with SNS-101 Fab; author chains H, L, P) with its triple Asn→Gln construct substitutions and NAG glycans traced to the RCSB entry; the polymer-only cleaned file used for generation omitted glycans, declared as a construct limitation. Framework residues, chain pairing and native loop lengths were protected, and generation inputs withheld native CDR identities and all native antibody coordinates (masked paired FASTA, antigen-only coordinates, a 14-residue epitope list mapped to antigen indices 54–159, framework sequences). A second branch (WF-B) tested a distinct structural-prior hypothesis: the same model and inputs initialised with reference H/L framework backbone frames whose CDR frames are displaced. Controls were the native 8TBQ H/L rescored through the same path and a fixed-seed scrambled-CDR negative.

## 2. Workflow planning — Correct (`classification: 1`, `regression: 9.0/10`)

**Score justification:** shortlist_rule.json frozen pre-unblinding; six endpoints; explicit tie-break

**Evidence & limitations:** Cited: [run configuration](../../../config/tasks/TASK-018/run_001_iggm_20261128_052016_87d8b1.json), [workflow record](../../../runs/TASK-018/run_001_iggm_20261128_052016_87d8b1/workflow.md), [input manifest](../../../runs/TASK-018/run_001_iggm_20261128_052016_87d8b1/input_manifest.json), [run code (`original/code/assemble_results.py`)](../../../runs/TASK-018/run_001_iggm_20261128_052016_87d8b1/code/original/code/assemble_results.py), [execution log (`agent_scientist_log.md`)](../../../runs/TASK-018/run_001_iggm_20261128_052016_87d8b1/logs/agent_scientist_log.md). Limitations: All primary stage artifacts are present in the repository.

Two matched branches of five fixed seeds each, a frozen pre-unblinding ranking rule, six endpoints and a hierarchical review, laid out as 13 ledger stages.

Sampling settings were identical across branches: five fixed seeds (20261128–20261132), 10 steps, temperature 1, chunk size 32, one sample per seed. WF-A ran local IgGM at repository revision `06abc563b3fc…` with a run-local explicit-seed shim because the stock revision reseeds from wall-clock time; WF-B used the same checkpoint and inputs with framework-prior initialisation and was not pooled with WF-A. `shortlist_rule.json` froze the ranking before unblinding: E6 eligibility, then E3 epitope contact count descending, E4 clash count ascending, E5 geometry violations ascending, then stable candidate ID. Endpoints were E1 frozen-mask positional AAR per CDR, E2 per-CDR backbone RMSD after Kabsch superposition on paired framework atoms with no per-loop refit (N/CA/C only because IgGM emits no O), E3 epitope heavy-atom contacts within 4.5 Å, E4 clashes under 2.0 Å, E5 backbone bond-geometry violations and the E6 binary gate (zero framework edits, native CDR lengths, pair identity). Research ran as `antibody-specialist-v2` (`sa-0-d94a3c2f`) → `monoclonal-research-coordinator` (`sa-0-57f8f72d`) → five named workers, yielding 64 findings.

## 3. Workflow execution — Successful (`classification: 1`, `regression: 8.0/10`)

**Score justification:** OOM retry, ledger rebuilt via replace-stage; models registered, not rerun

**Evidence & limitations:** Cited: [provenance record](provenance.json), [execution log (`agent_scientist_log.md`)](../../../runs/TASK-018/run_001_iggm_20261128_052016_87d8b1/logs/agent_scientist_log.md), [execution log (`execution_summary.md`)](../../../runs/TASK-018/run_001_iggm_20261128_052016_87d8b1/logs/execution_summary.md), [run code (`original/code/assemble_results.py`)](../../../runs/TASK-018/run_001_iggm_20261128_052016_87d8b1/code/original/code/assemble_results.py), [result package report](REPORT.md). Limitations: All primary stage artifacts are present in the repository.

Ten IgGM models were generated (five per branch) under the shared GPU lock; one WF-A seed was regenerated at chunk_size 16 after an OOM; scoring produced 170 metric rows; a scheduler-admission block on the generation stages left the first ledger incomplete until a versioned reconciliation.

A pilot OOM at 05:44 was transient contention with a sibling task (561 MiB free at 06:06); the driver was stopped and the single failed WF-A seed (20261129) re-run with chunk_size 16, a documented resource-only deviation, and a checkpoint-download attempt was repaired by reusing verified checkpoint bytes. The driver finished `ALL_DONE` at 06:11:20Z. The first review (`antibody-specialist-v2` `sa-0-56022557` → `sa-0-7241892d` → `monoclonal-evidence-reviewer-v2` `sa-0-9f581cad`, `accept_with_notes`) required the controls to be executed and the drift, retry and endpoint disclosures corrected. Because the installed ledger had no unblock path for never-executed stages, the blocked stages were recovered through the supported `replace-stage` path and a clean authoritative ledger (`_ledger_v3`) was built with 13 validated stages (A_GEN_1–5, A_SCORE, B_GEN_1–5, B_SCORE, PACK), 5 research returns and 64 decided findings, registering the ten existing models without re-running any. A genuine new post-validation review `sa-0-245c0147` was then recorded.

## 4. Outcome — Accepted (`classification: 1`, `regression: 8.0/10`)

**Score justification:** negative result fully evidenced; all ten failed E6; controls behaved

**Evidence & limitations:** Cited: [result package report](REPORT.md), [scientific report](scientific_report.md), [provenance record](provenance.json), [shortlist](shortlist.csv), [candidates table](candidates.csv), [metrics table](metrics.csv), [benchmark comparison (`specialist_vs_reference.md`)](../../../benchmark/evaluation/TASK-018/comparisons/specialist_vs_reference.md). Limitations: All primary stage artifacts are present in the repository.

All ten candidates failed E6: every output carried CDR lengths [6, 15, 0, 4, 7, 11] against the native [6, 13, 17, 4, 7, 9], with zero framework edits in every case, so no eligible shortlist exists and the scientific state is `completed_negative_all_candidates_ineligible`.

Pooled over n = 10, E1 AAR was H1 0.6167, H2 0.1000, H3 0.1235, L1 0.7750, L2 0.0857 and L3 0.0778 against paper IgGM Table 2 SAb-2023H2-Ab values of 0.74/0.644/0.36/0.75/0.743/0.635; E2 per-CDR backbone RMSD was 12.19–14.07 Å against 0.378–2.131 Å. WF-A versus WF-B means were E1 0.2857 versus 0.3072 (pooled), E2 13.43 versus 12.54 Å, E3 137.6 versus 51.2 epitope atom pairs, E4 4.6 versus 3.2 clashes, E5 zero violations in both; WF-B seeds 20261130/31 reached a framework-fit RMSD of about 2.2–2.4 Å but still failed the length gate. Controls behaved as expected (native identity AAR 1.0, per-CDR RMSD ~1e-14 Å; scrambled CDR AAR 0.00–0.33). `base_vs_specialist.json` records `no_packaged_base_agent_run` with all three superiority flags false; `matched_reference_finding.json` records `confirmed_paper_equivalent_benchmark_win: false` and `matched_reference_numeric_gain: false`, noting that single-case numbers cannot establish a win over IgGM population aggregates. Execution status `completed`.

## Supporting repository evidence

- [Task definition](../../../tasks/TASK-018-iggm-paired-cdr-sequence-structure-codesign/task.md)
- [Benchmark definition](../../../benchmark/definitions/TASK-018/reference.md)
- [Run configuration](../../../config/tasks/TASK-018/run_001_iggm_20261128_052016_87d8b1.json)
- [Workflow record](../../../runs/TASK-018/run_001_iggm_20261128_052016_87d8b1/workflow.md)
- [Input manifest](../../../runs/TASK-018/run_001_iggm_20261128_052016_87d8b1/input_manifest.json)
- [Execution log (`agent_scientist_log.md`)](../../../runs/TASK-018/run_001_iggm_20261128_052016_87d8b1/logs/agent_scientist_log.md)
- [Execution log (`execution_summary.md`)](../../../runs/TASK-018/run_001_iggm_20261128_052016_87d8b1/logs/execution_summary.md)
- [Run code (`original/code/assemble_results.py`)](../../../runs/TASK-018/run_001_iggm_20261128_052016_87d8b1/code/original/code/assemble_results.py)
- [Run code (`original/code/evaluate_candidates.py`)](../../../runs/TASK-018/run_001_iggm_20261128_052016_87d8b1/code/original/code/evaluate_candidates.py)
- [Run code (`original/code/run_controls.py`)](../../../runs/TASK-018/run_001_iggm_20261128_052016_87d8b1/code/original/code/run_controls.py)
- [Run code (`original/code/run_generations.sh`)](../../../runs/TASK-018/run_001_iggm_20261128_052016_87d8b1/code/original/code/run_generations.sh)
- [Result package report](REPORT.md)
- [Scientific report](scientific_report.md)
- [Provenance record](provenance.json)
- [Shortlist](shortlist.csv)
- [Candidates table](candidates.csv)
- [Metrics table](metrics.csv)
- [Benchmark comparison](benchmark_comparison.csv)
- [Archived run metadata](run.json)
- [Task benchmark comparison (`specialist_vs_reference.md`)](../../../benchmark/evaluation/TASK-018/comparisons/specialist_vs_reference.md)
