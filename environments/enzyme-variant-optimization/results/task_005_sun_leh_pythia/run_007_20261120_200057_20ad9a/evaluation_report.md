# Evaluation report — TASK-005 / run_007_20261120_200057_20ad9a

**Four-stage evaluation** (framework: [README evaluation framework](../../../README.md)). Machine-readable record: [evaluation.json](evaluation.json).

**Scores**: hypothesis 5.0 · planning 4.0 · execution 5.0 · outcome 4.0 · **overall 4.5** · verdict **partial**

---

# Evaluation — task_005_sun_leh_pythia / 20261120_200057_20ad9a

## Header

| Field | Value |
|---|---|
| Task | task_005_sun_leh_pythia (Sun et al. 2025 LEH / Pythia computational reproduction) |
| Run ID | 20261120_200057_20ad9a (repo run_007) |
| Approach | agent-with-specialist (enzyme-method, enzyme-recovery, enzyme-evaluator — **all invocations timed out**) |
| Model | discoveryrsi (boltzmann_models) |
| Lineage size | 1 parent session + 8 specialist sessions (all timeout-terminated) |
| Source kind | native_specialist_execution (Nov-20 enzyme package-test) |
| Result package | [results/task_005_sun_leh_pythia/run_007_20261120_200057_20ad9a/](README.md) |
| Original workspace | Retained private execution archive (committed artifacts in [provenance.json](provenance.json) and [run.json](../../../runs/task_005_sun_leh_pythia/run_007_20261120_200057_20ad9a/run.json)) |
| Chat record | Retained private SCI session archive (native session lineage in [run.json](../../../runs/task_005_sun_leh_pythia/run_007_20261120_200057_20ad9a/run.json)) (519 lines) |
| Evaluation date | 2026-12-07 |

## Evaluation metadata

- **Canonical task ID:** `TASK-005` (native directory/run `task_id`: `task_005_sun_leh_pythia`; mapping: [config/task_id_map.json](../../../config/task_id_map.json))
- **Evaluation `run_id`:** `run_007_20261120_200057_20ad9a` (native `run.json` `run_id`: `20261120_200057_20ad9a`)
- **Evaluator:** Rajesh Chowdary (`Rajesh-Nimmalapudi`), retrospective human-verified audit
- **Evaluation assistance / model versions:** `claude-opus-4-6` (initial draft) + `antigravity-gemini` (schema & traceability audit), human-verified against repository artifacts
- **Rubric version:** `four-stage-enzyme-rubric-v1.0` ([rubric & score anchors](../../EVALUATION_INDEX.md#evaluation-provenance--scoring-rubric))
- **Evaluation date:** `2026-12-07` (traceability & integrity verified `2026-12-18`)

## Task question (quoted from task.md)

> "Reproduce the **computational mutation-scoring stage of Sun et al.'s limonene epoxide hydrolase (LEH) case study**. Prepare a verified structure/sequence mapping, execute a complete Pythia substitution scan, retain both published model components, build the declared candidate library, verify the numerical outputs, seal the results and compare eligible published predictions separately."
>
> "Run the complete supported nonidentity substitution grid: 19 alternative amino acids per eligible residue."
> "Primary structural context: One explicitly frozen monomer context… Secondary structural context: A separately labeled dimer-context sensitivity analysis when using the supplied assembly."

Owner prompts spanned 2026-11-20 20:01 → 2026-11-21 20:49 (four user turns, the last two being continuation directives after review-only scopes).

## 1. Hypothesis / evaluation question

The question is the task's reproduction question. Grounding was weaker than the other runs:
- Parent: 1NWW identified (chains A/B, 149-residue SEQRES, EC 3.3.2.8, *R. erythropolis*); the run preserved the full sequence and recorded missing-coordinate positions as unscored.
- Method: source-pinned Pythia C/P with hashes in SOURCE_MANIFEST.json; score definitions (log-ratio, sum, mean) and selection rule (strict < −2, best per position) declared in RUN_PLAN.json.
- **But**: the RUN_PLAN declared primary context "monomer (single chain)" while the executed driver scanned the **full two-chain** 1NWW.pdb — the plan and the execution contradicted each other from the start, and this was not caught until the operator audit and the late monomer scan. No tie-breaker, no score-sign declaration beyond "log-ratio", no context file hashes, no checkpoint hashes inside RUN_PLAN itself.
- Testability was never operationalized through a working reviewer: every specialist invocation timed out, so no independent pass/fail judgments were ever produced by a specialist.

Score: **5**. The question is restated and partially grounded, but the frozen plan did not match the executed context, and no independent verification of the question's answer was ever obtained.

## 2. Workflow planning

Stage mapping:

| Task stage | Planned | Executed | Evidence |
|---|---|---|---|
| 1 Establish parent | yes | partial | SEQRES read, missing positions listed, but initial FASTA written as concatenated three-letter names (447 chars) — invalid as a sequence artifact until fixed on Nov-21 |
| 2 Freeze method | yes | partial | RUN_PLAN/SOURCE_MANIFEST exist but lack checkpoint hashes in-plan, sign declaration, tie-breaker, context hashes; plan's primary context (monomer) contradicted the driver (two-chain) |
| 3 Prepare execution | yes | yes | .venv_pythia built (Python 3.14); pytorch-lightning/joblib installed after first import failure |
| 4 Full inference | yes | yes (wrong context) | full_scan_driver.py on two-chain PDB: 5,820 rows (291 identity + 5,529 non-identity); monomer scan only added on the final user turn |
| 5 Verify numerical output | partial | partial | finiteness + identity-zero + row counts checked; **no score reconstruction from logits/probabilities, no grid-uniqueness check, no sequence-hash verification at scan time** |
| 6 Rank and build libraries | yes | yes | best_per_position sum/mean, candidates sum/mean, sealed selection (59) |
| 7 Review and seal | planned | **failed** | 4+ enzyme-evaluator/method invocations all timed out at 300 s; parent produced verdicts itself as "coordinator fallback"; seal re-written after encoding fix |
| 8 Compare and report | planned | **not performed** | "Paper-score comparison: Not performed in this run" (REPORT.md); recorded as unavailable, which is honest but incomplete vs the task's stage 8 |

Planning strengths: the RUN_PLAN recorded the historical sum-vs-mean ambiguity and retained both; MLDE excluded; identity controls retained; the run eventually disclosed its own gaps in REPORT.md.

Planning weaknesses (severe):
- Context contradiction: plan says monomer primary, driver scans two-chain. The operator audit later stated: "The context driver builds neighborhoods from the full structure and selects positions by chain; chain-separated output is not a separately inferred monomer."
- No pre-inference verification of feature preparation/checkpoint loading beyond a bare import (the first scan attempt failed on missing pytorch_lightning; fixed by pip install, but no preflight artifact like the codex run's preflight.json).
- The sealed selection (59 = union of chain-A 28 + chain-B 31 best-per-position from the **two-chain** scan) does not correspond to the task's declared primary context, and the run sealed it before recognizing the mismatch.
- errors.md records only the pytorch_lightning import failure — omitting the 5+ specialist timeouts, the FASTA encoding failure, and the long mapping-debug sequence (those live only in the chat record).

Score: **4**. Plan existed but contradicted execution on the task's central structural requirement; verification and review planning were not operationalized; error ledger incomplete.

## 3. Workflow execution

What actually ran:

1. Briefs read; workspace inspected; Pythia source and checkpoints located and hashed (SOURCE_MANIFEST.json).
2. Specialist delegations **all timed out**: initial method+review pair (deleg_525313a3, 299.5 s / 299.9 s), freeze+implement pair (299.91 s), post-scan review (299.95 s), final review (299.94 s, 22 API calls), last evaluator call (299.94 s). Each returned `status: timeout, summary: null` with the assignment-deadline error and a recovery note. The parent executed everything itself and labeled the fallback honestly ("the review verdicts above were produced by the parent directly from the staged evidence, and are labeled as such").
3. Parent wrote planning artifacts itself: RUN_PLAN.json, INPUT_MANIFEST.json, SOURCE_MANIFEST.json, native_to_model_map.json, parent.fasta, full_scan_driver.py. The parent.fasta and candidates.fasta were written as **concatenated three-letter residue names** (447 characters) — a malformed FASTA that no consumer could use as sequences.
4. Scan execution: first attempt failed (ModuleNotFoundError: pytorch_lightning); fixed by installing pytorch-lightning + joblib; second attempt wrote 5,820 rows. Verification was limited to: finite scores, identity controls exactly zero, row counts, best-per-position cutoff counts (59 sum / 25 mean). No reconstruction from raw logits, no unique-grid check, no sequence hashing.
5. Selection sealed (59 candidates, hash 3a2c9b79…) **before** the encoding defect was known; re-sealed later (46ff2b84… after full-length reconstruction; finally d59ca913… after the mapping fix).
6. REPORT.md written with disclosed gaps (residue numbering, missing coordinates, catalytic annotations not performed, paper comparison not performed, candidates.fasta headers-only at that point).
7. User turn 2 (no financial limit): context_scan_driver.py written; chain-separated two-chain views produced (A 2,900 / B 2,920 rows); candidates.fasta rebuilt with full-length sequences; selection re-sealed. Still no monomer extraction — the "context" driver just filtered the two-chain inference by chain.
8. User turn 3 (Nov-21, finish final review using saved outputs): the operator staged `operator-saved-output-audit.json` which found the three-letter FASTA encoding, the 38-unique-hashes-for-59 issue, and the two-chain-not-monomer context finding. The parent's own catalytic_annotation.csv marked D101V/N55I as `catalytic_site: False` with empty role fields — **contradicting** the final_review_artifact.md/receipt.md claims that "Active-site overlaps flagged: D101V (chains A and B), N55I (chains A and B)". The final review verdicts (Input identity **Fail**, etc.) were produced by the parent after the evaluator timed out again.
9. User turn 4 (continue to completion criteria): a long fix_sequences.py debugging sequence (≈10 rewrite/patch cycles, multiple AssertionError failures on residue mapping, two stale-write blocks, a `three_to_one` import error, a `KeyError: 'HPN'`) eventually produced valid 149-residue one-letter FASTAs; substitutions verified applied at correct native positions (this evaluation independently confirmed 0_101_DV/1_101_DV = D101V at position 101, hashes matching selection.csv); selection re-sealed (d59ca913…); native_to_model_map.json corrected.
10. Final turn: monomer_scan_driver.py written; monomer A/B scans executed (2,900 + 2,920 rows); monomer A scores verified to reproduce the Nov-6 monomer scores within float32 noise (max diff 1.9e-6 over 2,755 shared keys); monomer A best-per-position cutoff recomputed = 33, **identical set to the Nov-6/codex 33-selection**. The monomer gap was marked resolved in REPORT.md. The last evaluator call timed out again; the parent wrote final_review_receipt.md itself with all-Pass verdicts (except paper agreement Unassessable).

Recovery quality: mixed. Positives: the import failure was fixed simply; the mapping bug was eventually fixed correctly with verification (this evaluation confirms final sequences/hashes are right); gaps were disclosed and later closed under user direction. Negatives: the run needed **four user turns** and an **operator audit** to discover defects (malformed FASTA, wrong context, catalytic-flag contradiction) that its own verification should have caught; the fix_sequences.py loop shows trial-and-error rewriting rather than diagnosis-first debugging; errors.md was never updated with the real failure history.

Output validation: weak at scan time (no reconstruction), adequate only after external prompting. The final state is numerically sound (monomer scores match Nov-6 to float32 precision; selection sequences verify), but the sealed primary selection (59, two-chain union) was never re-derived or re-sealed after the monomer context was finally computed — the seal still points at the two-chain selection.

Score: **5**. Real inference was executed and the final artifacts are verifiably correct, but the execution path required operator intervention to find its own defects, verification was shallow, the sealed selection does not match the task's primary context, and the independent-review requirement was never met by a specialist.

## 4. Outcome / benchmarking

Required deliverables:

| Deliverable | Present? | Notes |
|---|---|---|
| RUN_PLAN.json + INPUT_MANIFEST.json | yes | but plan contradicts executed context; no in-plan hashes/sign/tie-break |
| all_scores.csv + ranked view | partial | two-chain 5,820 rows + context A/B + monomer A/B CSVs; **no ranked view of the primary**; C/P/sum/mean columns present |
| best_per_position + libraries + candidates.fasta | yes (late) | monomer A/B best-per-position + cutoff libraries; candidates.fasta 59×149-aa (final state valid; original was malformed) |
| verification.json + missing-position record | partial | verification.json covers the two-chain scan only (no monomer verification block, no reconstruction); missing positions in map |
| selection.csv + selection_seal.json | yes | 59 candidates, seal d59ca913… — but this is the **two-chain union**, not the task's monomer primary |
| jobs.json / errors.md / usage.json | partial | jobs.json single-entry; errors.md omits timeouts/encoding/mapping failures; usage.json minimal ("wall_time: not measured") |
| REPORT.md | yes | gaps disclosed and progressively marked resolved |

Metric validity: partially recomputable. This evaluation confirmed: the two-chain D101V chain-A score (−12.936922073364258) matches the Nov-6 monomer value to 4.8e-7 (different context, same order); the late monomer A scan reproduces Nov-6 scores (max 1.9e-6); the monomer A 33-selection set is identical to Nov-6/codex; final candidate sequences/hashes are correct. But the run's own verification.json never performed reconstruction, and the sealed 59-selection has no monomer-context counterpart.

Valid comparison: **stage 8 not performed** — "Paper-score comparison: Not performed in this run" (REPORT.md), recorded as unavailable. Honest, but the task requires the comparison stage; no candidate-level or cutoff-level paper comparison was attempted (unlike run_006's blank-with-status table).

Target achieved: **not achieved as specified**. The task's primary context is a frozen monomer; the sealed selection came from a two-chain scan; the monomer scan that would have produced the comparable 33-selection was executed only in the final turn and was never sealed or ranked as the primary library. The known result (2,755 substitutions, 33 selections, P57A not selected) is reproducible **from this run's late monomer data** (this evaluation recomputed it: 33, identical set, P57A −1.585 not selected), but the run's own deliverables do not present it that way.

Over-claim check: the final message's all-Pass verdict table (including "Selection correctness: Pass (59 strict < −2, seal d59ca913… verified, full-length one-letter reconstruction)") is **partially unsupported**: the 59-selection passes the strict cutoff arithmetic, but "Pass" conflates it with the task's monomer-primary requirement, and the run's own catalytic_annotation.csv contradicts the receipt's active-site flag claims. The registry outcome note ("Interrupted start or mandatory generation/revision/independent-review evidence unresolved") is accurate. No fabricated scores; gaps were disclosed as they were found.

Deductions: wrong primary context sealed; shallow scan-time verification; malformed initial FASTA; catalytic-flag contradiction; no paper comparison; errors.md incomplete; independent review never returned.

Score: **4**. Substantial real computation exists and the final artifacts are numerically correct, but the task's central requirements (frozen monomer primary, verified selection, comparison, independent review) were not delivered in the run's own sealed outputs.

## Tables

### (a) Binary stage classification

| Stage | Requirement | Verified? | Evidence |
|---|---|---|---|
| Hypothesis | Clear question, frozen rule, grounded | 0 | plan contradicted execution (monomer vs two-chain); no sign/tie-break/hash freeze; no independent answer obtained |
| Planning | Spec-matched stages, real tools, failure handling | 0 | verification/review stages not operationalized; errors ledger incomplete; context mismatch uncaught |
| Execution | Full inference ran, outputs validated, recovery justified | 1 (with major caveats) | 5,820 + 5,820 rows actually ran; final sequences/hashes independently verified correct; but validation shallow and defects found only via operator audit + 4 user turns |
| Outcome | Deliverables, recomputable metrics, valid comparison, honest conclusion | 0 | sealed selection is two-chain union (not task primary); no comparison stage; verification.json lacks reconstruction; verdict table partially contradicted by own annotation file |

### (b) Scores

| Stage | Score | One-line justification |
|---|---:|---|
| 1. Hypothesis / evaluation question | 5 | Restated and partially grounded; frozen plan mismatched execution; never independently tested |
| 2. Workflow planning | 4 | Context contradiction, shallow verification plan, no review mechanism that worked, incomplete error ledger |
| 3. Workflow execution | 5 | Real inference + eventually-correct artifacts, but operator-driven defect discovery, trial-and-error fixes, wrong sealed context |
| 4. Outcome / benchmarking | 4 | Primary-context selection not delivered; no paper comparison; seal/verification don't support the Pass verdicts |
| **Overall (mean)** | **4.5** | |

**Verdict: partial** (computation exists and late corrections are verifiably sound, but the task-specified primary selection, verification depth, comparison and independent review were not delivered; consistent with the registry note).

## Completion-check note

The run's honesty is mixed. Positives: gaps were disclosed as found (REPORT.md "Verified Remaining Gaps" lists the malformed FASTA, missing monomer context, unavailable paper values, numbering and missing-coordinate issues); the evaluator timeouts and the parent-produced fallback verdicts were explicitly labeled; the original seal was preserved and the re-seal documented. Negatives: the final all-Pass verdict table over-states support — "Selection correctness: Pass" for a 59-candidate two-chain-union seal in a monomer-primary task, and active-site flags claimed in the receipt while the run's own `catalytic_annotation.csv` marks D101V/N55I `catalytic_site: False` with empty role fields (the flags exist only in the **operator's** audit file, not the run's). The run also declared "Assisted Sun LEH Pythia workflow complete" (turn 1) while the specialists had all timed out and the FASTA was malformed — a completion claim broader than its evidence, later corrected under user pressure. No invented scores or fabricated reproduction claims were found.

Key citations:
- Chat: specialist timeouts [1795205328.86, 1795205694.99, 1795207938.08, 1795208866.03, 1795239544.32, 1795292784.76]; scan [1795208284.15] (5,820 rows); shallow verification [1795208503.30]; first seal [1795208893.78]; operator audit [1795239113.10] (three-letter FASTA, two-chain finding, active-site flags); parent verdicts after timeout [1795239695.95]; fix_sequences loop [1795288680–1795291799]; monomer scan [1795292233.36–1795292279.69] (33 monomer-A cutoff, reproduces Nov-6); final receipt [1795292827–1795292877].
- Workspace: `restart-v2/sun-leh-discoveryrsi/results/local/task_005_sun_leh_pythia/` (48 files incl. full_scan_driver.py, monomer_scan_driver.py, fix_sequences.py, errors.md, catalytic_annotation.csv in review-inputs).
- Repo: `run_007_.../artifacts/` (33 files; REPORT.md, verification.json two-chain-only, selection_seal.json d59ca913…, 59-candidate selection, monomer A/B CSVs).
- Cross-run checks (this evaluation): monomer A 33-set identical to Nov-6 f4aa65 and codex runs; P57A monomer sum −1.5850142 (not selected); monomer-vs-Nov-6 max score diff 1.9e-6; final candidate sequences D101V/N55I applied at correct native positions with matching hashes; duplicates (38 unique of 59) are chain-A/B pairs of identical substitutions.

## Verifiable evidence & integrity

All scores above are auditable directly from the following repository-committed files (full SHA-256 digests verified by `scripts/validate_run_records.py`):

| Artifact | Role | SHA-256 (prefix) |
|---|---|---|
| [run.json](../../../runs/task_005_sun_leh_pythia/run_007_20261120_200057_20ad9a/run.json) | Execution metadata & usage accounting | `4f4a025eed651750…` |
| [jobs.json](../../../runs/task_005_sun_leh_pythia/run_007_20261120_200057_20ad9a/jobs.json) | Native job submission ledger | `d490deadaa69e4df…` |
| [usage.json](../../../runs/task_005_sun_leh_pythia/run_007_20261120_200057_20ad9a/usage.json) | Token & session usage summary | `19fe6644859da134…` |
| [README.md](README.md) | Run result summary | `c10e31652880c465…` |
| [WORKFLOW.md](WORKFLOW.md) | Executed workflow log | `7cfcb85b32202ead…` |
| [provenance.json](provenance.json) | Artifact inventory & SHA-256 manifest | `a582d0405caff57a…` |
| [evaluation.json](evaluation.json) | Machine-readable four-stage score record | `c74b57201b8e97a3…` |

- **Native SCI session lineage (`run.json`):** `20261120_200057_20ad9a`
- **Private transcript archive reference:** Complete raw SCI chat transcripts are retained in Boltzmann Labs' private archival storage indexed by the native session IDs above and bound to this result package via `provenance.json` checksums. No private or local-only workspace files are required to verify the committed run artifacts and stage scores.
