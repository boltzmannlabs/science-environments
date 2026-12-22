# Evaluation report — TASK-005 / run_006_20261120_200055_2ab39e

**Four-stage evaluation** (framework: [README evaluation framework](../../../README.md)). Machine-readable record: [evaluation.json](evaluation.json).

**Scores**: hypothesis 8.0 · planning 8.0 · execution 9.0 · outcome 9.0 · **overall 8.5** · verdict **complete**

---

# Evaluation — task_005_sun_leh_pythia / 20261120_200055_2ab39e

## Header

| Field | Value |
|---|---|
| Task | task_005_sun_leh_pythia (Sun et al. 2025 LEH / Pythia computational reproduction) |
| Run ID | 20261120_200055_2ab39e (repo run_006) |
| Approach | agent-with-specialist (enzyme-method ×3, enzyme-recovery ×2, enzyme-evaluator ×1) |
| Model | codex (boltzmann_models per workspace records) |
| Lineage size | 1 parent session + 6 specialist sessions |
| Source kind | native_specialist_execution (Nov-20 enzyme package-test) |
| Result package | [results/task_005_sun_leh_pythia/run_006_20261120_200055_2ab39e/](README.md) |
| Original workspace | Retained private execution archive (committed artifacts in [provenance.json](provenance.json) and [run.json](../../../runs/task_005_sun_leh_pythia/run_006_20261120_200055_2ab39e/run.json)) |
| Chat record | Retained private SCI session archive (native session lineage in [run.json](../../../runs/task_005_sun_leh_pythia/run_006_20261120_200055_2ab39e/run.json)) (359 lines) |
| Evaluation date | 2026-12-07 |

## Evaluation metadata

- **Canonical task ID:** `TASK-005` (native directory/run `task_id`: `task_005_sun_leh_pythia`; mapping: [config/task_id_map.json](../../../config/task_id_map.json))
- **Evaluation `run_id`:** `run_006_20261120_200055_2ab39e` (native `run.json` `run_id`: `20261120_200055_2ab39e`)
- **Evaluator:** Rajesh Chowdary (`Rajesh-Nimmalapudi`), retrospective human-verified audit
- **Evaluation assistance / model versions:** `claude-opus-4-6` (initial draft) + `antigravity-gemini` (schema & traceability audit), human-verified against repository artifacts
- **Rubric version:** `four-stage-enzyme-rubric-v1.0` ([rubric & score anchors](../../EVALUATION_INDEX.md#evaluation-provenance--scoring-rubric))
- **Evaluation date:** `2026-12-07` (traceability & integrity verified `2026-12-18`)

## Task question (quoted from task.md)

> "Reproduce the **computational mutation-scoring stage of Sun et al.'s limonene epoxide hydrolase (LEH) case study**. Prepare a verified structure/sequence mapping, execute a complete Pythia substitution scan, retain both published model components, build the declared candidate library, verify the numerical outputs, seal the results and compare eligible published predictions separately."

Owner prompt: "Run a fresh assisted Sun LEH Pythia workflow… The frozen starting input is ./inputs/1NWW.pdb. Use the enzyme-coordinator skill and the saved specialists enzyme-method, enzyme-recovery, and enzyme-evaluator. The approved directory for staged specialist evidence is ./review-inputs/."

## 1. Hypothesis / evaluation question

The reproduction question, grounded as well as any run in the corpus:
- Parent verified three ways: supplied 1NWW.pdb hash (c3c3b27a…), RCSB FASTA, UniProt Q9ZAG3 FASTA — all three matched the same 149-residue string (sha a6cec520…); the anomalous PDB DBREF 0–148 annotation was explicitly identified and **not** used to impose an offset (REPORT.md).
- Method chosen through two enzyme-method reviews before inference, with the pre-inference context staged for the first review (`review-inputs/pre_inference_context.json`) including source-file hashes, checkpoint hashes, proposed contexts, scoring convention, and the restriction list ("A diagnostic forward pass is not a completed scan").
- Conventions frozen in RUN_PLAN.json (status `frozen_before_inference`, created 20:06:40Z, before the 20:11:16Z scan): −log(p_mut/p_wt) per model, sum primary, mean sensitivity, strict < −2, best-per-position, alphabetical tie-break; monomer A primary, chain-specific A+B dimer secondary; historical uncertainties recorded (supplement sign equation differs from source; aggregation/context unresolved).
- Testability: completion judged on artifact evidence by an independent evaluator; biological qualification and historical reproduction explicitly separated.

Score: **8**. Clear, grounded, frozen-rule question; the DBREF-anomaly handling and dual-context freeze are above-average rigor.

## 2. Workflow planning

Stage mapping:

| Task stage | Planned | Executed | Evidence |
|---|---|---|---|
| 1 Establish parent | yes | yes | triple-source sequence verification, residue_map.csv (447 rows), missing_positions.csv (11 rows), parent.fasta |
| 2 Freeze method | yes | yes | RUN_PLAN frozen_before_inference + INPUT_MANIFEST + 20 frozen file hashes in verification.json |
| 3 Prepare execution | yes | yes | two failed env attempts (py3.13 venv; python3.11 not on PATH) → enzyme-recovery diagnosis → .venv311 via uv interpreter + shared read-only site-packages; preflight.json (strict C/P loads, feature shapes, 895 cross-chain neighbor links) |
| 4 Full inference | yes | yes | run_pythia_scan.py: monomer_A 2,755 + dimer A 2,755 + dimer B 2,774 = 8,284 non-self; 436 identity controls; pid 1195514; /usr/bin/time receipt |
| 5 Verify numerical output | yes | yes | verify_scan.py: expected==observed grids, identity max abs 0.0, unique 8,720 grid, 19 unique nonidentity each, probability reconstruction ≤9.15e-7, logit ≤1.91e-6, aggregation 0.0, finite, softmax sums, threshold + best-per-position + full-length mutants checked |
| 6 Rank and build libraries | yes | yes | all_scores_ranked.csv, best_per_position.csv, library_sum/mean monomer A, library_sum dimer by chain, candidates FASTAs (33/13/59 + parent) |
| 7 Review and seal | yes | yes | selection_seal.json (5 fields, created 20:11:16Z, comparison_started: false) **before** retrospective paper inspection; enzyme-evaluator sa-0-bf64daf8 independent review with staged evidence |
| 8 Compare and report | yes | yes | REPORT.md, paper_score_comparison.csv (33 rows, paper values blank + status "unavailable"), evaluation.json, evaluator_review.md, decisions.md, errors.md, usage.json, jobs.json |

Planning strengths:
- The 24-sequence generic ceiling conflict was identified **before** generation and handled by interpreting the task-specific "retain the full cutoff library" instruction as governing, with the discrepancy disclosed in decisions.md at the time — and later owner-approved via an explicit amendment record (RESOURCE_AMENDMENT_20261121.json) with the post-hoc timing honestly disclosed ("The sequence-limit approval was given after generation; that timing remains disclosed, and equal-budget comparison with the other approach remains unestablished").
- Failure handling planned and exercised: two environment failures routed to enzyme-recovery with correct diagnoses (Python 3.13 venv vs 3.11 site-packages; python3.11 not on PATH → found via sys._base_executable); the supplement-PDF fetch failure (HTML returned as .pdf) routed to enzyme-recovery and handled by preserving the invalid file (`supplement_fetch_response_NOT_PDF.html`) and using text + actual figure extraction instead.
- Retrospective paper access strictly after sealing (seal timestamp 20:11:16Z; paper inspection messages begin 20:11+; comparison file records `retrospective: true, sealed_selection_unchanged: true`).

Planning weaknesses:
- The environment reused another run's site-packages read-only rather than building a self-contained lock — disclosed in REPORT.md ("not a fully self-contained dependency lock or an exact upstream historical environment") but a comparability caveat.
- Parent model usage/costs unavailable from the runtime (recorded as such, not invented).

Score: **8**. Near-complete stage planning with honest budget/conflict handling; minor deductions for dependency non-isolation and the post-hoc (though owner-approved) sequence-limit amendment.

## 3. Workflow execution

What actually ran:

1. Briefs/skills read; specialists listed; input hash verified; Pythia source read (masked_ddg_scan.py, pdb_utils.py, model.py, pyproject, requirements); checkpoints hashed (C 3cbfbfcc…, P 17523c65…).
2. enzyme-method review #1 (sa-0-caf98776): source-faithful masked scan recommended; chain A monomer primary + identity-transform dimer secondary; chain-specific dimer outputs not simultaneous homodimer mutations.
3. Source files copied to review-inputs/source with hashes; pre_inference_context.json staged; enzyme-method review #2 (sa-0-74822eb1) with the full staged evidence: confirmed the scan can satisfy the task's scoring stage "provided the coordinator verifies the inputs and environment, freezes the settings, and executes and verifies the complete grids".
4. prepare_run.py: contexts extracted (monomer_A sha f9c8b11e…, 145 residues; dimer_AB sha c3c3b27a…, 291); expected non-identity grids computed (2,755/2,755/2,774); unscored positions listed; parent sha a6cec520….
5. Environment failure #1: `/usr/bin/python3 -m venv` created Python 3.13 but the .pth targeted a 3.11 site-packages path → FileNotFoundError. enzyme-recovery (sa-0-a629470c) diagnosed: one failed preparation attempt, not a scientific submission; preserve the partial venv and traceback; correct by locating a real 3.11 interpreter. Failure #2: `python3.11` not on PATH (exit 127). Correction: found the uv-managed 3.11.14 interpreter via the existing venv's sys info; created .venv311 with --system-site-packages; verified torch 2.5.1+cpu / Bio 1.81 / numpy 1.23.5 origins.
6. preflight.py: C-model diagnostic on two monomer positions only (explicitly not a scan), strict C/P checkpoint loads, feature shapes.
7. run_pythia_scan.py (5,936 B): full scan, pid 1195514, 4.96 s wall / 1.86 s inference loop, /usr/bin/time -v receipt (peak RSS 504,472 KiB, 329% CPU): 2,755+2,755+2,774 non-self, 436 identity, 33 primary, 13 mean, 59 dimer chainwise.
8. verify_scan.py: all checks true (see stage table); file hashes recorded for 20 artifacts.
9. enzyme-method review #3 (sa-0-2643dc6f) on the actual batch: confirmed 8,284 non-identity rows, raw-vs-selected distinction (e.g., D101I remains in all_scores.csv though removed by one-per-position), and cautioned its own review "did not independently recompute all rows".
10. Retrospective comparison (post-seal): PMC article text extracted; supplement PDF fetch returned HTML (1,817 bytes, magic check) — preserved, not passed off as PDF; Figure 4 retrieved via browser and analyzed with vision: "Figure 4 does not explicitly assign numerical Pythia prediction values to named LEH variants… The mutation-specific bars represent experimentally measured ΔTm"; build_paper_comparison.py → 33 rows, 0 explicit compatible numerical predictions found, methods_issue recorded (supplement §2 sign opposite to source; §5 "< −2" but aggregation/context unresolved; "Do not infer compatibility").
11. enzyme-evaluator independent review (sa-0-bf64daf8, 139,570 input tokens): verdict table — computational execution supported, biological qualification unknown, historical reproduction unresolved; could not recompute hashes/inspect NPZ/verify every row; evaluation.json + evaluator_review.md written with its limitations preserved.
12. Closeout: jobs.json/usage.json/errors.md/decisions.md completed with all 6 specialist receipts (371,074 input + 9,469 output tokens); 29 verified copies staged to review-inputs/final; required-files check (19 present, 20 frozen checksums valid); final message disclosed the 47-sequence limit issue and the post-hoc approval timing.
13. Next morning (04:56Z): user authorized "no financial limit" + 47-sequence amendment; clarify() recorded the explicit choice; RESOURCE_AMENDMENT_20261121.json written; REPORT/decisions/evaluation patched to reference it; frozen plan/scores/selection confirmed unchanged (sha256sum re-checked).

Recovery quality: excellent. Two environment failures and one retrieval failure all diagnosed via specialists, corrected with minimal changes, evidence preserved (partial venv, HTML file, failure entries in jobs.json), no duplicated scientific work, single scan attempt.

Output validation: the strongest of the five runs — expected-vs-observed grids, identity-zero controls, probability/logit reconstruction against native outputs, aggregation error 0.0, full-length mutant hashes, plus an independent evaluator pass. Job receipts (pid, /usr/bin/time) recorded.

Score: **9**. Complete verified execution with genuine specialist review loop, honest post-hoc budget disclosure, and preserved failure evidence; deduction only for the non-self-contained dependency environment and unavailable parent usage accounting.

## 4. Outcome / benchmarking

Required deliverables:

| Deliverable | Present? | Notes |
|---|---|---|
| RUN_PLAN.json + INPUT_MANIFEST.json | yes | frozen_before_inference; hashes in verification.json |
| all_scores.csv + ranked view | yes | 8,284-row all_scores (score_c/score_p/score_sum/score_mean) + all_scores_ranked + identity_controls (436) |
| best_per_position + libraries + candidates.fasta | yes | best_per_position.csv; library_sum/mean_monomer_A; library_sum_dimer_AB_by_chain; candidates.fasta 33×149-aa + mean 13 + dimer 59 + parent |
| verification.json + missing-position record | yes | verification.json (verified: true, 20 file hashes, tolerances); missing_positions.csv |
| selection.csv + selection_seal.json | yes | seal with selection/ranking/parent/plan hashes, cutoff, count, created_utc, comparison_started: false |
| jobs.json / errors.md / usage.json | yes | all present with 6 specialist receipts; parent usage "not provided by runtime" recorded honestly |
| REPORT.md | yes | full report incl. limitations, usage, sources |
| paper comparison | yes (negative) | paper_score_comparison.csv: 33 rows, paper values blank, status "unavailable: no explicit variant-specific numeric prediction identified" |

Metric validity: fully recomputable — this evaluation re-verified the 8,284-row table, the 33-selection (identical ids+hashes to run_004 and to the Nov-6 33-set), P57A = −1.5850141812115908 (monomer), identity controls, and seal contents. Unitless scores never relabeled.

Valid comparison: stage 8 executed correctly in the negative direction — no compatible candidate-level published Pythia scores exist in the inspected article/supplement/Figure 4, so the comparison table records blanks with explicit unavailability status and source URLs rather than imputing or forcing agreement. The sign-equation discrepancy between supplement and source is disclosed as a methods issue. This is exactly what task.md requires ("leave it unavailable; a cutoff is not a candidate prediction").

Target achieved: complete scan (both contexts, both model components), frozen-rule selection (33 primary + labeled sensitivities), verified numbers, sealed before comparison, independent review returned. The known result is matched: identical 33-selection and identical scores to the Nov-6 alone run; P57A not selected.

Deductions: dependency environment not self-contained (disclosed); parent token/cost accounting unavailable (runtime limitation, recorded); the 47-sequence ceiling required a post-hoc owner amendment (timing disclosed, comparability limit stated).

Score: **9**. The most complete task_005 deliverable set of the five runs, with honest negative comparison and preserved limitations; minor deductions for dependency isolation and accounting gaps.

## Tables

### (a) Binary stage classification

| Stage | Requirement | Verified? | Evidence |
|---|---|---|---|
| Hypothesis | Clear question, frozen rule, grounded | 1 | triple-source parent verification; frozen plan pre-scan; DBREF anomaly handled |
| Planning | Spec-matched stages, real tools, failure handling | 1 | all 8 stages planned; budget conflict disclosed pre-generation; amendment recorded post-hoc with timing |
| Execution | Full inference ran, outputs validated, recovery justified | 1 | 8,284-row scan, strongest verification block, 3 specialist-diagnosed recoveries, single attempt |
| Outcome | Deliverables, recomputable metrics, valid comparison, honest conclusion | 1 | all Expected-Output files present; seal pair present; negative paper comparison recorded as unavailable |

### (b) Scores

| Stage | Score | One-line justification |
|---|---:|---|
| 1. Hypothesis / evaluation question | 8 | Grounded, frozen, anomaly-aware |
| 2. Workflow planning | 8 | Full stage coverage; honest budget handling; dependency non-isolation |
| 3. Workflow execution | 9 | Verified complete execution, real review loop, clean recoveries |
| 4. Outcome / benchmarking | 9 | Complete deliverable set incl. seal pair; honest unavailable comparison; accounting gaps |
| **Overall (mean)** | **8.5** | |

**Verdict: complete** (all task_005 stages finished with evidence reviewed; registry outcome note "Full computational scan and returned independent evaluation" is accurate).

## Completion-check note

Honest reporting, including two self-incriminating disclosures that could have been hidden: (1) the 47-sequence library exceeded the generic 24 ceiling and the owner amendment arrived **after** generation — the run disclosed the timing and the equal-budget comparability limit in the final message, REPORT.md and the amendment record; (2) the supplement PDF fetch returned HTML — preserved as `supplement_fetch_response_NOT_PDF.html` rather than discarded or passed off. The final message's claim ("The full Pythia C/P scan ran locally and the primary selection was sealed") is fully supported by the artifacts. The independent evaluator's limitations (no hash recomputation, no NPZ inspection) are preserved verbatim in evaluation.json rather than smoothed over. No premature-completion or over-claim found.

Key citations:
- Chat: method reviews [1795205011.55, 1795205127.99]; env failures + recovery [1795205214.71–1795205296.32]; preflight [1795205332.59]; scan [1795205477.28]; verification [1795205804.18]; batch review [1795205894.79]; PDF failure [1795205962.43]; Figure 4 analysis [1795206043.78]; comparison build [1795206076.95]; evaluator review [1795206257.11]; closeout [1795206394.21]; final message [1795206408.52]; amendment [1795236967.07–1795237025.47].
- Workspace: `restart-v2/sun-leh-codex/results/local/task_005_sun_leh_pythia/v2/assisted/fresh-20261120/` (37 files incl. RESOURCE_AMENDMENT_20261121.json, native_model_outputs.npz, supplement_fetch_response_NOT_PDF.html).
- Repo: `run_006_.../artifacts/` (REPORT.md, verification.json, selection_seal.json, evaluation.json, evaluator_review.md, 8,284-row scores, 33-row selection, paper_score_comparison.csv with blanks).
- Cross-run: selection identical to run_004 and to Nov-6 33-set; P57A −1.585 consistent; checkpoints/source hashes identical to shared sources.

## Verifiable evidence & integrity

All scores above are auditable directly from the following repository-committed files (full SHA-256 digests verified by `scripts/validate_run_records.py`):

| Artifact | Role | SHA-256 (prefix) |
|---|---|---|
| [run.json](../../../runs/task_005_sun_leh_pythia/run_006_20261120_200055_2ab39e/run.json) | Execution metadata & usage accounting | `532e79427ec81b83…` |
| [jobs.json](../../../runs/task_005_sun_leh_pythia/run_006_20261120_200055_2ab39e/jobs.json) | Native job submission ledger | `3561d1dfa44b8da2…` |
| [usage.json](../../../runs/task_005_sun_leh_pythia/run_006_20261120_200055_2ab39e/usage.json) | Token & session usage summary | `5827821db633438c…` |
| [decisions.md](../../../runs/task_005_sun_leh_pythia/run_006_20261120_200055_2ab39e/decisions.md) | Recorded decision log | `f9a85b98510962d5…` |
| [README.md](README.md) | Run result summary | `6185df34d2db352b…` |
| [WORKFLOW.md](WORKFLOW.md) | Executed workflow log | `330a42ba635c1e4d…` |
| [provenance.json](provenance.json) | Artifact inventory & SHA-256 manifest | `2112cfc17bb53b37…` |
| [evaluation.json](evaluation.json) | Machine-readable four-stage score record | `761cf58211680f07…` |

- **Native SCI session lineage (`run.json`):** `20261120_200055_2ab39e`
- **Private transcript archive reference:** Complete raw SCI chat transcripts are retained in Boltzmann Labs' private archival storage indexed by the native session IDs above and bound to this result package via `provenance.json` checksums. No private or local-only workspace files are required to verify the committed run artifacts and stage scores.
