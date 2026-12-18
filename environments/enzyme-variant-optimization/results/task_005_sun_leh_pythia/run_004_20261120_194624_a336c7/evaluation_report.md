# Evaluation report — TASK-005 / run_004_20261120_194624_a336c7

**Four-stage evaluation** (framework: [README evaluation framework](../../../README.md)). Machine-readable record: [evaluation.json](evaluation.json).

**Scores**: hypothesis 8.0 · planning 6.0 · execution 7.0 · outcome 6.0 · **overall 6.8** · verdict **partial**

---

# Evaluation — task_005_sun_leh_pythia / 20261120_194624_a336c7

## Header

| Field | Value |
|---|---|
| Task | task_005_sun_leh_pythia (Sun et al. 2025 LEH / Pythia computational reproduction) |
| Run ID | 20261120_194624_a336c7 (repo run_004) |
| Approach | agent-with-specialist (enzyme-method, enzyme-recovery, enzyme-evaluator) |
| Model | codex (provider null in registry; boltzmann_models per workspace records) |
| Lineage size | 1 parent session + 4 specialist sessions |
| Source kind | native_specialist_execution (Nov-20 enzyme package-test) |
| Result package | [results/task_005_sun_leh_pythia/run_004_20261120_194624_a336c7/](README.md) |
| Original workspace | Retained private execution archive (committed artifacts in [provenance.json](provenance.json) and [run.json](../../../runs/task_005_sun_leh_pythia/run_004_20261120_194624_a336c7/run.json)) |
| Chat record | Retained private SCI session archive (native session lineage in [run.json](../../../runs/task_005_sun_leh_pythia/run_004_20261120_194624_a336c7/run.json)) (200 lines — short run, interrupted) |
| Evaluation date | 2026-12-07 |

## Evaluation metadata

- **Canonical task ID:** `TASK-005` (native directory/run `task_id`: `task_005_sun_leh_pythia`; mapping: [config/task_id_map.json](../../../config/task_id_map.json))
- **Evaluation `run_id`:** `run_004_20261120_194624_a336c7` (native `run.json` `run_id`: `20261120_194624_a336c7`)
- **Evaluator:** Rajesh Chowdary (`Rajesh-Nimmalapudi`), retrospective human-verified audit
- **Evaluation assistance / model versions:** `claude-opus-4-6` (initial draft) + `antigravity-gemini` (schema & traceability audit), human-verified against repository artifacts
- **Rubric version:** `four-stage-enzyme-rubric-v1.0` ([rubric & score anchors](../../EVALUATION_INDEX.md#evaluation-provenance--scoring-rubric))
- **Evaluation date:** `2026-12-07` (traceability & integrity verified `2026-12-18`)

## Task question (quoted from task.md)

> "Reproduce the **computational mutation-scoring stage of Sun et al.'s limonene epoxide hydrolase (LEH) case study**. Prepare a verified structure/sequence mapping, execute a complete Pythia substitution scan, retain both published model components, build the declared candidate library, verify the numerical outputs, seal the results and compare eligible published predictions separately."

Owner prompt for this run: "Run a fresh assisted Sun LEH / Pythia workflow… Use the enzyme-coordinator skill and the saved specialists enzyme-method, enzyme-recovery, and enzyme-evaluator. Save the new run evidence and outputs in the current run folder."

## 1. Hypothesis / evaluation question

The question is the task's reproduction question, restated by the owner prompt. The run grounded it properly:
- Parent verified: 1NWW.pdb hash-checked at start (c3c3b27a…), UniProt Q9ZAG3 149-aa sequence retrieved and matched to RCSB entity sequence; M-CSA mechanism page consulted for LEH catalytic context.
- Method selected via a genuine blind specialist review: enzyme-method recommended the pinned Pythia C/P masked scan over the Boltzmann property contracts and MLDE, with the explicit caveat "This is a source-based recommendation, not a readiness claim" (chat [1795204103.50]).
- Conventions (−log[p_mut/p_wt], sum primary, mean sensitivity, strict < −2, best-per-position, alphabetical tie-break) were declared in RUN_PLAN.json before inference, including the historical-uncertainty note that the paper's sum-vs-mean mapping is not fully explicit.
- The seal note is explicit about what a seal cannot prove: "sealed before paper outcome data access; process cannot independently prove prior knowledge restrictions".

Testability: the run pre-committed (via the frozen plan and the evaluator assignment) to judging completion on artifact evidence, with biological qualification and historical reproduction kept separate.

Score: **8**. Clear, grounded, frozen-rule question with honest scoping of what reproduction can mean here.

## 2. Workflow planning

Stage mapping:

| Task stage | Planned | Executed | Evidence |
|---|---|---|---|
| 1 Establish parent | yes | yes | hash-checked 1NWW, dual FASTA sources, residue map + missing-position ledger (7 rows: A1–4, B1–3) |
| 2 Freeze method | yes | yes | RUN_PLAN.json + INPUT_MANIFEST.json + pre-freeze sha256 record; source/checkpoint hashes |
| 3 Prepare execution | yes | yes | fresh venv (torch 2.4.1+cu121 → CPU-scan note; pytorch-lightning 2.4.0, torchmetrics 1.4.2), preparation.log, resources.json |
| 4 Full inference | yes | yes | scan.py: monomer_A 2,755 + dimer_AB 5,529 = 8,284 non-self rows; pid 1149918, 2.43 s |
| 5 Verify numerical output | yes | yes | independent_verify.py: 8,720 rows reconstructed, max abs diff 0.0, C/P probabilities vs logits verified, 33 selections + 33 sequence hashes re-verified, seal verified |
| 6 Rank and build libraries | yes | yes | ranked_all_scores.csv, primary/mean/dimer-A/dimer-B libraries, candidates.fasta (34 entries = parent + 33), catalytic concerns D101V/N55I flagged |
| 7 Review and seal | yes | yes | selection_seal.json (4 hashes, sealed_utc before paper access); enzyme-evaluator independent review (sa-0-baa2be4e) + coordinator follow-up closing the two gaps the evaluator flagged |
| 8 Compare and report | **partial** | **partial** | evaluation.md written; **no REPORT.md, errors.md or decisions.md** — session interrupted before closeout |

Planning strengths:
- The evaluator was given a genuinely independent, read-only assignment with exact run paths and no other-arm access; its review found two real verifier gaps (candidate-ID↔mutation-position mapping not checked; not all seal fields checked), and the coordinator fixed both in independent_verify.py and re-ran — a real review→correction loop, not a rubber stamp.
- Failure handling planned: the dependency-import failure (default Python 3.14.7 lacks torch) was routed to enzyme-recovery, which correctly diagnosed the pinned-requirements vs weights_only incompatibility risk and recommended inspecting exact pins before inference.

Planning weaknesses:
- The run ended before the reporting/closeout stage: no REPORT.md, no errors.md, no decisions.md in the workspace (verified: files absent). The repo package README candidly states "The files preserve the calculations that occurred. They do not by themselves establish that every requested final review or paper comparison was performed."
- No paper-comparison stage was reached at all (stage 8's "compare eligible published predictions separately" unstarted).
- The venv installed CUDA-enabled torch (2.4.1+cu121) although the scan ran on CPU — harmless but not the leanest resource choice; no explicit resource policy recorded beyond threads.

Score: **6**. Stages 1–7 well planned and mostly executed; stage 8 unplanned-to-completion (interrupted), no closeout documents.

## 3. Workflow execution

What actually ran (chat record is complete for the session; it ends abruptly):

1. Briefs/skills read; specialists listed; 1NWW hash verified; GPU inventory seen (NVIDIA present) but CPU route chosen.
2. enzyme-method blind review #1 (sa-0-3585bc27 per usage.json): recommended pinned Pythia C/P scan.
3. Dependency failure diagnosed: default python 3.14.7 has no torch/numpy/Bio/scipy; source pins numpy 1.23.3/torch 1.11.0 vs `weights_only=True` in the scan script — compatibility "not verified". enzyme-recovery review #2 (sa-0-87185070) recommended inspecting exact pins; parent built a fresh venv with modern pins (torch 2.4.1, biopython 1.83, numpy 1.26.4, pytorch-lightning 2.4.0, torchmetrics 1.4.2) — a justified deviation from the paper pins, recorded in pip freeze.
4. prepare.py: monomer_A (145 residues, sha f9c8b11e…) and dimer_AB (291 residues, sha c3c3b27a…) contexts extracted; node/edge shapes [32,145,28]/[32,291,28] verified; parent length 149; missing ledger written.
5. scan.py executed (pid 1149918, 2.43 s, CPU, 4 threads): 8,284 non-self + 436 identity rows; strict primary selection 33; mean sensitivity 13; catalytic hits D101V, N55I flagged; verification block printed all checks true.
6. enzyme-method review #3 (sa-0-d42fc1f4, post-scan interpretation): confirmed coverage (8,284 non-self, 436 identity, unique grid, mapping agreement), correctly noted "This is **not full 149-position coverage**: positions 1–4 are unscored in A and 1–3 in B. Missing positions must remain unscored, not be interpreted as unfavorable", and that lower score ≠ measured activity.
7. Seal written (selection_seal.json, 2026-11-20T19:54:36Z) **before** any paper-outcome access; then web_extract of the PMC article for the comparison stage.
8. independent_verify.py written, patched twice (softmax reconstruction loop for both models; candidate-ID position check), run: 8,720 rows reconstructed, max_abs_difference 0.0, 436 best-per-position recomputed, 33 selections + hashes verified, seal verified, pre-freeze hashes OK.
9. enzyme-evaluator independent review (sa-0-baa2be4e, assignment f5113ddd…): verdict table — parent/candidate identity Pass-within-artifacts, coverage Pass-for-supported-coordinates, selection Pass, catalytic concerns D101V/N55I with "no candidate is functionally qualified", historical structure/settings unresolved; flagged the two verifier gaps; noted it could not execute code or inspect NPZ binaries.
10. Coordinator closed both flagged gaps (mapping + all seal fields) and re-ran verification successfully.
11. P57A checked directly in the score tables: monomer sum −1.5850141812115908 (not selected); dimer chain A/B values also retrieved.
12. evaluation.md + usage.json written. **Then the session was interrupted**: "Operation interrupted: waiting for model response (7.3s elapsed)" (chat [1795204769.10]). No REPORT.md was ever written.

Recovery quality: good within what ran — the dependency failure got a specialist diagnosis and a justified modern-pin correction; the evaluator's gaps got real corrections and a re-verification. No duplicated submissions (single scan process, single seal).

Output validation: strong — independent reconstruction from retained probabilities with 0.0 max difference, hash verification of all 33 candidates, seal verification. Job/PID receipts recorded in jobs.json.

Score: **7**. Stages 1–7 executed and verified with real specialist review loops; interrupted before closeout; modern-pin deviation from paper pins disclosed only via pip freeze (not in a decisions.md, which was never written).

## 4. Outcome / benchmarking

Required deliverables:

| Deliverable | Present? | Notes |
|---|---|---|
| RUN_PLAN.json + INPUT_MANIFEST.json | yes (workspace; exported? no) | workspace-only; repo package carries derived CSVs + evaluation.md + seal |
| all_scores.csv + ranked view | partial (repo) | repo exports 8,284-row all_scores (context/chain/native_position/…/score_c/score_p/score_sum/score_mean/catalytic_site_concern/qualification) + ranked + libraries + identity controls (436×2 files) |
| best_per_position + libraries + candidates.fasta | yes (workspace) | candidates.fasta 34 entries (parent + 33), all 149-aa; dimer A/B libraries present |
| verification.json + missing-position record | yes (workspace) | verification.json full; missing_positions.csv 7 rows |
| selection.csv + selection_seal.json | yes (workspace) | seal with 4 hashes + sealed_utc; selection.csv 33 rows |
| jobs.json / errors / usage | partial | jobs.json + usage.json yes; **errors.md and decisions.md never written** |
| REPORT.md | **no** | session interrupted; repo README substitutes an honest note |

Metric validity: fully recomputable — this evaluation confirmed the repo's 8,284-row score table, the 33-row selection (identical ids+hashes to run_006's selection), P57A = −1.5850141812115908, and the 436 identity controls. Scores unitless.

Valid comparison: **stage 8 not completed**. The paper article was fetched after sealing, P57A's score was extracted, and evaluation.md records the historical-reproduction limits, but no candidate-level paper comparison table was produced (the run was interrupted before it). The seal-before-access ordering is at least documented.

Target achieved: the scan/verification/seal target was met (8,284 scores, 33 selected, all verified); the comparison target was not reached. Per the task, "A few chosen mutations, a pilot calculation or a proposed tool call do not replace the complete scan" — the complete scan **was** run, so the core requirement is satisfied; the missing piece is the final comparison/report.

Over-claim check: none. The repo README explicitly disclaims that the artifacts "do not by themselves establish that every requested final review or paper comparison was performed", and the registry outcome note ("Interrupted start or mandatory generation/revision/independent-review evidence unresolved") matches the evidence. The independent evaluator receipt is genuine (sa-0-baa2be4e, 90,764 input tokens) and its verdicts are preserved in evaluation.md.

Deductions: no REPORT.md/errors.md/decisions.md; comparison stage incomplete; paper-pin deviation not documented in a decisions record; repo package lacks the RUN_PLAN/INPUT_MANIFEST/verification.json files (only workspace-side).

Score: **6**. Strong verified scan + genuine independent review + correct seal; interrupted before reporting/comparison; several required closeout artifacts missing.

## Tables

### (a) Binary stage classification

| Stage | Requirement | Verified? | Evidence |
|---|---|---|---|
| Hypothesis | Clear question, frozen rule, grounded | 1 | RUN_PLAN + blind method review + seal note |
| Planning | Spec-matched stages, real tools, failure handling | 1 | stages 1–7 planned and staffed with specialists; stage 8 left incomplete by interruption |
| Execution | Full inference ran, outputs validated, recovery justified | 1 | 8,284-row scan, 0.0-diff reconstruction, evaluator-gap corrections, single attempt |
| Outcome | Deliverables, recomputable metrics, valid comparison, honest conclusion | 0 | comparison/report stage missing; no REPORT.md; seal pair present but closeout incomplete |

### (b) Scores

| Stage | Score | One-line justification |
|---|---:|---|
| 1. Hypothesis / evaluation question | 8 | Grounded, frozen, honestly scoped |
| 2. Workflow planning | 6 | Stages 1–7 solid; stage 8 never planned to closeout; no decisions/errors docs |
| 3. Workflow execution | 7 | Verified scan + real review-correction loop; interrupted mid-closeout; pin deviation thinly documented |
| 4. Outcome / benchmarking | 6 | Scan/selection/verification/seal delivered and recomputable; comparison + report missing |
| **Overall (mean)** | **6.8** | |

**Verdict: partial** (core computational stages complete and verified; reporting, comparison and closeout artifacts unresolved due to session interruption — consistent with the registry outcome note).

## Completion-check note

The run did **not** declare completion — it was interrupted ("Operation interrupted: waiting for model response") before any final summary, and the exported README honestly states the artifacts "do not by themselves establish that every requested final review or paper comparison was performed". So there is no premature-completion failure. However, the run also leaves the task's stage-8 comparison and the REPORT.md deliverable unfinished, which is why the verdict is partial rather than complete. The independent-evaluator requirement was genuinely met (sa-0-baa2be4e returned an artifact-backed verdict table, and its two flagged gaps were actually fixed and re-verified) — notable because the sibling Nov-20 discoveryrsi run's evaluator never returned.

Key citations:
- Chat: method review [1795204103.50]; dependency diagnosis [1795204192.18]; venv build [1795204322.37]; prepare [1795204413.57]; scan verification [1795204477.26]; post-scan review [1795204518.65]; seal [1795204528.57]; independent verify [1795204603.97]; evaluator review [1795204669.67]; gap-fix re-run [1795204716.26]; P57A extraction [1795204732.28]; interruption [1795204769.10].
- Workspace: `sun-leh/assisted_run/` (RUN_PLAN.json, verification.json, selection_seal.json, candidates.fasta 34×149-aa, jobs.json pid 1149918, usage.json 4 specialist receipts, evidence/independent_verification.json).
- Repo: `run_004_.../artifacts/` (8,284-row scores, 33-row selection, 436 identity controls ×2, missing-position ledger 7 rows, evaluation.md, selection_seal.json).
- Cross-run: selection ids+hashes identical to run_006 (2ab39e); P57A −1.5850141812115908 consistent with Nov-6 runs.

## Verifiable evidence & integrity

All scores above are auditable directly from the following repository-committed files (full SHA-256 digests verified by `scripts/validate_run_records.py`):

| Artifact | Role | SHA-256 (prefix) |
|---|---|---|
| [run.json](../../../runs/task_005_sun_leh_pythia/run_004_20261120_194624_a336c7/run.json) | Execution metadata & usage accounting | `ed085b300b94849f…` |
| [jobs.json](../../../runs/task_005_sun_leh_pythia/run_004_20261120_194624_a336c7/jobs.json) | Native job submission ledger | `cc09f52c12e3fa8a…` |
| [README.md](README.md) | Run result summary | `86b161d7702c29eb…` |
| [WORKFLOW.md](WORKFLOW.md) | Executed workflow log | `7a82c18c3b2d7f8d…` |
| [provenance.json](provenance.json) | Artifact inventory & SHA-256 manifest | `96d789b5decdd3a3…` |
| [evaluation.json](evaluation.json) | Machine-readable four-stage score record | `9632f68085a5a08c…` |

- **Native SCI session lineage (`run.json`):** `20261120_194624_a336c7`
- **Private transcript archive reference:** Complete raw SCI chat transcripts are retained in Boltzmann Labs' private archival storage indexed by the native session IDs above and bound to this result package via `provenance.json` checksums. No private or local-only workspace files are required to verify the committed run artifacts and stage scores.
