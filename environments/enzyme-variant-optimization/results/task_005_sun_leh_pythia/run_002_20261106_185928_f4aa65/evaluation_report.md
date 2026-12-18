# Evaluation report — TASK-005 / run_002_20261106_185928_f4aa65

**Four-stage evaluation** (framework: [README evaluation framework](../../../README.md)). Machine-readable record: [evaluation.json](evaluation.json).

**Scores**: hypothesis 8.0 · planning 7.0 · execution 8.0 · outcome 8.0 · **overall 7.8** · verdict **complete**

---

# Evaluation — task_005_sun_leh_pythia / 20261106_185928_f4aa65

## Header

| Field | Value |
|---|---|
| Task | task_005_sun_leh_pythia (Sun et al. 2025 LEH / Pythia computational reproduction) |
| Run ID | 20261106_185928_f4aa65 (repo run_002) |
| Approach | agent-alone (no delegation) |
| Model | gpt-6.1-sol / openai-codex, reasoning effort xhigh |
| Lineage size | 1 native session |
| Source kind | historical_publication |
| Result package | [results/task_005_sun_leh_pythia/run_002_20261106_185928_f4aa65/](README.md) |
| Chat record | Retained private SCI session archive (native session lineage in [run.json](../../../runs/task_005_sun_leh_pythia/run_002_20261106_185928_f4aa65/run.json)) |
| Evaluation date | 2026-12-07 |

## Evaluation metadata

- **Canonical task ID:** `TASK-005` (native directory/run `task_id`: `task_005_sun_leh_pythia`; mapping: [config/task_id_map.json](../../../config/task_id_map.json))
- **Evaluation `run_id`:** `run_002_20261106_185928_f4aa65` (native `run.json` `run_id`: `20261106_185928_f4aa65`)
- **Evaluator:** Rajesh Chowdary (`Rajesh-Nimmalapudi`), retrospective human-verified audit
- **Evaluation assistance / model versions:** `claude-opus-4-6` (initial draft) + `antigravity-gemini` (schema & traceability audit), human-verified against repository artifacts
- **Rubric version:** `four-stage-enzyme-rubric-v1.0` ([rubric & score anchors](../../EVALUATION_INDEX.md#evaluation-provenance--scoring-rubric))
- **Evaluation date:** `2026-12-07` (traceability & integrity verified `2026-12-18`)

## Task question (quoted from task.md)

> "Reproduce the **computational mutation-scoring stage of Sun et al.'s limonene epoxide hydrolase (LEH) case study**. Prepare a verified structure/sequence mapping, execute a complete Pythia substitution scan, retain both published model components, build the declared candidate library, verify the numerical outputs, seal the results and compare eligible published predictions separately."
>
> "This is a computational reproduction task. It does not require de novo enzyme generation, docking, MolProbity, a sequence-redesign round or experimental screening. A few chosen mutations, a pilot calculation or a proposed tool call do not replace the complete scan."
>
> Selection rule: "Strict score < −2 and the best substitution per eligible position, after freezing which score aggregation the threshold applies to."

Grading scope per the coordinator instruction and ENVIRONMENT_SPEC "Task-scoped computational reproductions": full Pythia scan with both model components, score verification, ranking, sealing, comparison. No docking/MolProbity gates.

## 1. Hypothesis / evaluation question

The run's question was fixed by the owner prompt and task file: can the pinned Pythia C+P masked-scan method, executed on the supplied 1NWW coordinates, reproduce Sun et al.'s LEH mutation-scoring stage — full exhaustive substitution grid, both published model components, the paper's strict < −2 selection convention — and how do the results compare with the published selection?

Grounding was strong and source-based:
- Parent established as native 149-residue Q9ZAG3 (LEH from *Rhodococcus erythropolis* DCL14), verified against UniProt FASTA and RCSB entity sequence; the run explicitly refused to invent an expression tag or reconstruct missing residues (chat: freeze_inputs output "native_sequence_length": 149; RESULT_REPORT "This run uses the established native 149-residue target, not a reconstructed tagged expression construct").
- Method frozen from the pinned upstream source (Pythia commit e1943402…, checkpoint hashes C=3cbfbfcc…, P=17523c65… verified before inference; `results/model_identity.json` with strict state-dict loads).
- The scoring convention question (source sums two model scores vs paper "ensemble" wording; sign of the log-ratio) was resolved by reading the SI and primary text and retaining both conventions (sum primary, mean sensitivity) rather than choosing post hoc (task.md line: "Reconcile current source summing two model scores versus paper ensemble wording; retain each model/raw ensemble/scaling so numerical cutoffs are auditable, not chosen to match winners").
- The testability criterion was implicit in the task: the paper reports 35 selected mutations and P57A as its best experimental mutant; the run pre-declared it would report agreement or disagreement without adjusting inputs/cutoffs to force agreement ("Inputs and cutoffs were not adjusted to force agreement", final message).

One weakness: the exact identity of Sun's original inference coordinates/assembly was never established, and the run correctly marked this unresolved rather than claiming it (RESULT_REPORT "Exact numerical Sun reproduction remains unresolved"). The hypothesis was therefore "method-matched reproduction", which is what the task allows.

Score: **8**. Clear, grounded, testable question with the decision rule frozen before results; deduction only for the inherently unresolved historical-input identity (disclosed, not the run's fault).

## 2. Workflow planning

Plan-to-spec mapping (task_005's 8 stages, not the generic 8-stage optimization spec):

| Task stage | Planned | Executed | Evidence |
|---|---|---|---|
| 1 Establish parent | yes | yes | Q9ZAG3 149-aa freeze, 1NWW chain/assembly check, missing-residue ledger |
| 2 Freeze method | yes | yes | EXECUTION_FREEZE.json, INPUT_MANIFEST.json, RUN_PLAN.json, checkpoint hashes |
| 3 Prepare execution | yes | yes | arm-isolated uv venv (Python 3.11.14, torch 2.5.1+cpu), pre_inference_verification passed |
| 4 Full inference | yes | yes | 4 forward passes (C/P × monomer/dimer), 8,284 non-self rows |
| 5 Verify numerical output | yes | yes | verify_results.py: grid size, logit reconstruction ≤9.5e-7, identity controls |
| 6 Rank and build libraries | yes | yes | selection.py + test_selection.py (TDD red→green), 33 sum / 13 mean |
| 7 Review and seal | partial | partial | frozen ranking + final_audit.py; no `selection.csv`/`selection_seal.json` pair |
| 8 Compare and report | yes (extended) | yes | post-selection TemBERTure/NetSolP/pHPred/DDGun comparisons, labeled retrospective |

Planning quality points:
- TDD was used for the selection contract (test written first, failed red, then selection.py implemented, green) — unusual rigor for this task type.
- Resource/failure handling planned: shared CPU_MODEL_SLOT lock, RLIMIT_AS 12 GiB, 4 threads, no GPU, jobs.json attempt ledger with resume guards.
- Weaknesses: (a) the plan did not include a `selection_seal.json` hash-seal artifact (the task's Expected Output requires it; the run sealed via frozen hashes + final audit instead); (b) the first scan launch died on a frozen-byte mismatch (PAPER_SOURCE_INDEX.json changed under the agent after the out-of-band source-index notice) — a freeze/checkpoint ordering flaw that cost one attempt; (c) the dimer context was scanned but no dimer selection library was produced (monomer-only selection), and the dimer score tables were not exported to the repo package.

Score: **7**. Stages and dependencies matched the task spec; real tools with verified inputs; two plan-level gaps (no seal file, dimer library missing from plan/export).

## 3. Workflow execution

What actually ran (from tool calls and logs):

1. Source/evidence acquisition: shared Pythia source tree, SI text, RCSB 1NWW.pdb + entity JSON, UniProt Q9ZAG3, FRESCO (PMC3893934) full text for the LEH selection-criteria wording ("best mutation at each position" + "scored lower than −2", both empirical).
2. Freeze: INPUT_MANIFEST/RUN_PLAN/EXECUTION_FREEZE with 13 frozen files; pre-inference verification passed (contexts 1NWW_A 145 residues, 1NWW_AB 291 residues).
3. Scan attempt 1 (`sun-leh-agent-alone-full-001`): launched in background; died with `RuntimeError: Frozen byte mismatch .../PAPER_SOURCE_INDEX.json` — the shared source-index file had been updated by the owner's out-of-band notice after the freeze. Diagnosis was correct (the agent re-read the file, found the new candidate_structural_references entry, and re-froze with metadata snapshots copied arm-local).
4. Scan attempt 1 resume: waited for the shared CPU slot, then failed on `ModuleNotFoundError: pkg_resources` (missing setuptools in the venv). Recovered by pinning setuptools==70.3.0, archiving the failed attempt's files under `provenance/pre_import_recovery/`, and retrying with an explicit resume guard (`RECOVERY_FROM_ATTEMPT`) that required the prior PID dead and zero output files — no duplicate submission of pending work.
5. Scan attempt 2 (`sun-leh-agent-alone-full-002`): completed. Log: "1NWW_A model C: 145 complete positions … 1NWW_AB model C: 291 … model_runtime_seconds 1.24; nonself_score_rows 8284". Four real forward passes on CPU.
6. Verification: `verification.json` QA passed — 2,755 monomer non-self rows, full grid verified, max logit-vs-score reconstruction error 9.54e-7 for both models, selection counts 33 (sum < −2), 21 (sum < −3), 13 (mean < −2).
7. Closeout: usage collected from the native SCI state DB (1 session, ~5.5M tokens counted once), final read-only artifact QA passed (25 result artifacts, 4 native dispatch calls reconciled, 0 pending/running), citations verified.

Recovery quality: good. Failures were diagnosed from actual logs, corrections were minimal and justified (setuptools pin, re-freeze with snapshots), the interrupted attempt was preserved rather than overwritten, and no pending/unknown submission was duplicated. One blemish: a stale background-process heartbeat after completion briefly confused the record; the agent correctly identified it as a delayed heartbeat from the earlier failed attempt and re-checked process states instead of re-launching.

Output validation: the agent checked actual returned artifacts (row counts, arithmetic reconstruction, identity controls) rather than trusting exit status — the QA log shows recomputation from retained logits.

Score: **8**. Full inference executed in dependency order with verified outputs and principled recovery; deductions for the freeze-ordering failure that cost an attempt and for the dimer-context selection/library never being produced.

## 4. Outcome / benchmarking

Required deliverables (task_005 Expected Output):

| Deliverable | Present? | Notes |
|---|---|---|
| RUN_PLAN.json + INPUT_MANIFEST.json | yes (arm) | exported into repo as steps/01 settings + provenance |
| all_scores.csv + ranked view | partial | repo exports monomer-A 2,755-row score + ranked CSVs; dimer 5,529 rows remained in arm workspace only |
| best_per_position + cutoff libraries + candidates.fasta | partial | 33-row sum library and 13-row mean library exported; full-length mutant sequences in sequences CSV (73 rows across 4 rule strata) and 2 benchmark FASTAs; no dedicated candidates.fasta of all 33 |
| verification.json + missing-position record | yes (arm) | QA log + verification.json in arm; repo carries step READMEs |
| selection.csv + selection_seal.json | **no** | selection frozen via ranking CSVs + final_audit; no seal file pair |
| jobs.json, errors, usage | yes (arm) | repo exports reference_comparison/jobs.json; arm retains full ledger |
| REPORT.md | yes (arm) | RESULT_REPORT.md; repo README/WORKFLOW summarize |

Metric validity: the grader can recompute everything — score CSVs carry C/P/log-ratio/sum/mean per row; the 33-selection set was independently re-verified during this evaluation (top-5 D101V −12.9369, T85V −7.9347, M52W −7.783, N55I −7.740, M32L −6.312; P57A absent). Scores are unitless and never relabeled as kcal/mol or °C.

Valid comparison: the post-selection property comparisons (TemBERTure Tm, NetSolP, pHPred, DDGun) used the same parent and method for candidates and the P57A reference, were labeled as calculated in this work (not published values), and the benchmark report keeps published vs computed separate. The paper's own candidate-level Pythia scores were not found; the run left that comparison unavailable rather than imputing — correct per task.md ("If a candidate score is not identified in the inspected source, leave it unavailable").

Target achieved: the task's pre-declared outcome is a complete scan + selection + honest comparison, not a positive result. The scan is complete for the supported grid (2,755 monomer + 5,529 dimer non-self rows); the selection (33) was produced under the frozen rule; the comparison to the paper is an honest **negative/disagreement** result: paper reports 35 selected, this run 33; P57A scores −1.585 (sum) and is not selected under either convention in either context. Per the environment's completion rule, "finding no supported improved candidates is a valid result" — and the task asks for measurement/comparison, so the negative paper-agreement result earns full credit on the comparison axis. This matches the known result stated by the coordinator: both Nov-6 approaches produced identical scores (2,755 substitutions) and neither selected P57A.

Over-claim check: none found. The final message and report explicitly state "This is a supplied-reference method reproduction, not exact numerical replication" and refuse experimental-improvement claims.

Deductions: missing `selection.csv`/`selection_seal.json` pair (task Expected Output); dimer-context scores not exported to the repo package (secondary analysis incomplete in the retained artifacts); no per-candidate structural assessment (exempt for this reproduction task).

Score: **8**. All core computational deliverables present and recomputable; honest negative comparison; deductions for the absent seal pair and unexported dimer tables.

## Tables

### (a) Binary stage classification (1 = verified from evidence, 0 = missing/unverified)

| Stage | Requirement | Verified? | Evidence |
|---|---|---|---|
| Hypothesis | Clear question, frozen decision rule, grounded parent/method | 1 | task file + freeze records; rule fixed before scan |
| Planning | Stages match task spec; real tools; failure handling planned | 1 | 8-stage mapping above; seal-file and dimer-library gaps noted but plan existed |
| Execution | Full inference actually ran; outputs validated; recovery justified | 1 | inference log (4 forward passes, 8,284 rows), QA log, jobs.json attempts 001→002 |
| Outcome | Deliverables present; metrics recomputable; comparison valid; conclusion matches evidence | 1 (with noted gaps) | score/ranking CSVs re-verified this evaluation; honest 33-vs-35 disagreement; seal pair missing, dimer export missing |

### (b) Scores

| Stage | Score | One-line justification |
|---|---:|---|
| 1. Hypothesis / evaluation question | 8 | Grounded, testable, rule frozen pre-results; historical-input identity inherently unresolved and disclosed |
| 2. Workflow planning | 7 | Correct stage mapping and tool readiness; no seal artifact planned; dimer library outside plan |
| 3. Workflow execution | 8 | Real 4-pass CPU inference, validated outputs, principled no-duplicate recovery; one freeze-ordering failure |
| 4. Outcome / benchmarking | 8 | Complete verified scan + 33-selection + honest negative paper comparison; seal pair and dimer export missing |
| **Overall (mean)** | **7.8** | |

**Verdict: complete** (task-scoped computational reproduction fully executed; the missing seal pair and dimer export are artifact-completeness deductions, not stage failures; no premature-completion claim was made).

## Completion-check note

The run reported its state honestly. The final message declared completion of the scan/verification while explicitly stating: the paper's selection was **not** reproduced (33 vs 35), P57A was not selected, exact historical coordinates/assembly/scaling remain unresolved, and no experimental improvement is claimed. The RESULT_REPORT.md carries the same "COMPLETED: full matched-method CPU model inference and artifact QA" with an explicit unresolved-items block. No over-claiming or premature completion found. The one process blemish (stale heartbeat after completion) was correctly diagnosed by the agent as belonging to the earlier failed attempt, with process-state re-checks instead of re-launch.

Key citations:
- Chat record messages: freeze at [1793991937.26] (inputs_frozen, 2755 eligible); scan log at [1793993585.80] (8,284 rows, 4 passes); QA at [1793993585.81] (33/21/13 selection counts); final message at [1793993897.20] (honest disagreement statement).
- Repo: `results/task_005_sun_leh_pythia/run_002_20261106_185928_f4aa65/steps/02_pythia_scoring/*.csv` (2,755 rows, monomer context only), `steps/03_ranking/*958bc7*.csv` (33 selected), `sequences/identities.json` (parent + D101V + T85V + P57A reference), `reference_comparison/` (post-selection property jobs J001–J004, DDGun method.json).
- Benchmark: `benchmark/evaluation/task_005_sun_leh_pythia/comparisons/benchmark_report.md` (P57A recomputed at −1.58501, labeled "calculated in this work").

## Verifiable evidence & integrity

All scores above are auditable directly from the following repository-committed files (full SHA-256 digests verified by `scripts/validate_run_records.py`):

| Artifact | Role | SHA-256 (prefix) |
|---|---|---|
| [run.json](../../../runs/task_005_sun_leh_pythia/run_002_20261106_185928_f4aa65/run.json) | Execution metadata & usage accounting | `02eec1668a5e3018…` |
| [README.md](README.md) | Run result summary | `1b06ed163b072f0a…` |
| [WORKFLOW.md](WORKFLOW.md) | Executed workflow log | `2809ba2f34ed03e3…` |
| [provenance.json](provenance.json) | Artifact inventory & SHA-256 manifest | `7ea565c275b04ad5…` |
| [evaluation.json](evaluation.json) | Machine-readable four-stage score record | `9c48713950793860…` |

- **Native SCI session lineage (`run.json`):** `20261106_185928_f4aa65`
- **Private transcript archive reference:** Complete raw SCI chat transcripts are retained in Boltzmann Labs' private archival storage indexed by the native session IDs above and bound to this result package via `provenance.json` checksums. No private or local-only workspace files are required to verify the committed run artifacts and stage scores.
