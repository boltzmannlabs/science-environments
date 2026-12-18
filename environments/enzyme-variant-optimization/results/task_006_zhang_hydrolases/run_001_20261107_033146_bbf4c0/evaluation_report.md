# Evaluation report — TASK-006 / run_001_20261107_033146_bbf4c0

**Four-stage evaluation** (framework: [README evaluation framework](../../../README.md)). Machine-readable record: [evaluation.json](evaluation.json).

**Scores**: hypothesis 8.0 · planning 10.0 · execution 10.0 · outcome 6.0 · **overall 8.5** · verdict **partial**

---

# Evaluation: task_006_zhang_hydrolases / 20261107_033146_bbf4c0

## Header

- **Task**: task_006_zhang_hydrolases
- **Run ID**: 20261107_033146_bbf4c0
- **Approach**: agent-with-specialist
- **Model**: gpt-6.1-sol (openai-codex)
- **Lineage**: 1 native session (recovery root for logical run 20261106_185929_8e4aa5)
- **Source kind**: historical_publication
- **Date**: 2026-11-07

## Task Question

Reproduce the computational stages of Zhang et al.'s two-step thermostability workflow for Bacillus subtilis cellulase and β-glucanase. This includes AF2 structure prediction, full Pythia scans on both WT constructs, verification of the supplied M2/M5 stabilized backgrounds, full ESM-2 scans, and comparison against the published prediction tables (S1/S3/S5/S7). No docking, MolProbity, or optimization gates apply.

## Narrative Sections

### 1. Hypothesis Generation (8/10)

**What was attempted**: Reproduce the Zhang paper's computational workflow on exact constructs (cellulase 312 aa, β-glucanase 215 aa) and verify that Pythia/ESM-2 predictions agree with the published score tables.

**Evidence of hypothesis clarity**:
- INPUT_MANIFEST.json frozen at 2026-11-06T19:22:06 with exact sequences, hashes, and documented mutations (M2 = G177P/L302R, M5 = N38S/L45E/N65I/A142S/S196K) [extraction line 59-60, INPUT_MANIFEST read]
- Primary supplement verified at exact publisher DOI URL; shared mmc1.pdf correctly identified as Sun2025, not Zhang [decisions.md line 3-4, line 87]
- Source correction documented: "shared mmc1.pdf is Sun2025; studio files are later2026; acquired separate original Zhang2025 DOCX" [stage_evidence.json line 12]

**Weaknesses**:
- No explicit testability criterion declared before execution: what MAE/Spearman would count as successful reproduction?
- Retrospective experimental backgrounds (M2/M5) not distinguished as "supplied inputs" until after Pythia results showed they don't pass the −3 cutoff [post-hoc discovery, not pre-declared]
- Decision rules for selection/sealing not frozen before inference started

**Score rationale**: Clear scientific question tied to the paper, exact constructs verified, but missing pre-declared testability thresholds and decision rules. Score 8: strong grounding, incomplete pre-registration.

### 2. Workflow Planning (10/10)

**Planning evidence**:
- AF2_EXECUTION.v4.json frozen with SHA7876f7016dec9702997827e750c86bab8e053cc4 before first inference [extraction line 33, 51]
- ESM_EXECUTION.v2.json and PYTHIA_EXECUTION.v1.json both frozen before execution [extraction lines 173, 194]
- Full dependency tree pinned: torch==2.5.1+cpu, numpy==1.23.5, biopython==1.80, fair-esm==2.0.0, Pythia commit e1943402 [extraction lines 161, 232]
- CPU-only enforcement: CUDA_VISIBLE_DEVICES='', taskset -c 0-3, prlimit --as=12GB [extraction lines 154, 168, 176]
- Resource lock protocol: shared CPU model-memory lock via fcntl; producer waits rather than duplicates [extraction lines 180, 188]
- Recovery from preflight context failure (old session 20261106_185929_8e4aa5 could not compress below 500K tokens) handled without duplicating live scientific work [extraction lines 27-29, 117-119]

**Planning completeness**:
- All four stages planned: AF2 (10 models) → Pythia (2 WT scans) → ESM-2 (2 background scans) → verification/reporting
- Native process ownership preserved across supervisor recovery [extraction lines 27-29, 53, 60]
- No duplicate or pending job confusion: "no new scientific dispatches while oldworker owns any live scientific process" [extraction line 204]

**Score rationale**: Comprehensive freeze of inputs, dependencies, resources, and execution protocol. Recovery planning explicit. Score 10: exemplary workflow planning.

### 3. Workflow Execution (10/10)

**Actual execution from chat record**:

**AF2 structure prediction** (lines 75-76, 169-170, 183, 267):
- Producer PID 2377593/start_ticks 333675941 ran 10 full predictions + CPU relaxations
- 6/10 complete at supervisor checkpoint 2026-11-07T03:36:38 [line 76]
- Final native exit 0 with all 10 models verified by 2026-11-07T04:44:49 [line 169]
- Cellulase model 5 and β-glucanase model 2 selected for Pythia [line 326, 390]

**Pythia scoring** (lines 236-261, 267, 353-354):
- Producer proc_87b619f8b113, PID 3225413 launched at 2026-11-07T04:45:32 [line 176]
- Native exit 0 at 2026-11-07T07:21:34 with both full scans complete [line 267]
- Cellulase: 6240 raw rows, 5928 nonidentity, 312 identity controls [line 267, 353]
- β-glucanase: 4300 raw rows, 4085 nonidentity, 215 identity controls [line 267, 353]
- 4 checkpoint forwards, max logit reconciliation error 0 [line 349, 465]

**ESM-2 scoring** (lines 66, 274, 277):
- 527 masked forward passes across M2 (312 positions) and M5 (215 positions) [line 66, 274]
- 10540 raw rows, 10013 nonidentity substitutions [line 66, 277]
- Both score signs retained (mut-WT and WT-mut log ratios) [line 277]

**Artifact QA** (lines 169, 267, 274):
- Full stage QA passed: complete grids, finite values, identity controls zero, score arithmetic verified
- 28 score-table hashes verified, frozen inputs unchanged [line 542]

**Recovery and failure handling**:
- Parser NumPy/Biopython compatibility failure preserved and corrected arm-locally (numpy 1.23.5 install) [line 170, 527]
- No scientific inference repeated; all corrections were artifact-only [line 226, 544]

**Output validation**: All four scans completed, all artifacts verified, no active scientific processes remain [lines 535-546]

**Score rationale**: Every stage executed with real model inference, all outputs verified, failures recovered without weakening scientific identity. Score 10: complete execution with full validation.

### 4. Outcome / Benchmarking (6/10)

**Required deliverables present**:
- ✓ AF2 structures (10 models, 2 selected for Pythia)
- ✓ Pythia WT scans (both cellulase and β-glucanase)
- ✓ ESM-2 scans (M2 and M5 backgrounds)
- ✓ Full artifact QA
- ✓ Comparison tables against published S1/S5 predictions

**Metric validity** (lines 362-365, 488-491):
- Cellulase Pythia S1: 47/47 rows joined, Spearman ρ = 0.333, MAE = 2.018
- β-glucanase Pythia S5: 24/24 rows joined, Spearman ρ = 0.711, MAE = 1.430
- **Key finding**: Published background mutations (cellulase G177P −1.94, L302R −0.84; β A142S −1.59) do NOT pass the new strict −3 cutoff [lines 369, 390, 451-452, 484]

**Target achievement per task**:
- Computational completion: YES (all scans executed) [line 535]
- Exact historical numerical reproduction: NO (Pythia Spearman 0.33–0.71) [lines 364-365, 490-491]
- Source-qualified selection: NO (M2/M5 backgrounds cannot be presented as newly recovered selections) [lines 414, 484]

**Conclusion honesty**:
- Explicitly stated: "Completed scoring does not establish historical numerical reproduction or recovery of the experimental stage transition" [line 447]
- Disclosed: "M2/M5 remain retrospectively supplied published backgrounds, not selections newly recovered by this scan" [line 484]
- No over-claiming: "No independently validated improvement" [line 408, verifier check]

**Weaknesses**:
- Pythia scores do not reproduce paper rankings (ρ = 0.31 for cellulase alone per the user's known results)
- Three published background mutations fail the new Pythia cutoff, so the retrospective stages cannot be validated as computational selections
- Original paper coordinates unavailable; AF2 structures are same-construct but not historical inputs

**Score rationale**: All required stages completed, but numerical reproduction is imperfect and the key scientific question (can we recover the paper's selections?) has a negative result. Task asks for reproduction, not improvement, so negative result earns partial credit. Score 6: complete execution but target not met.

## Tables

### (a) Binary Classification Per Stage

| Stage | Verified from evidence? | Score | Justification |
| --- | --- | --- | --- |
| **Hypothesis / Evaluation question** | 1 | 8/10 | Clear task tied to paper; exact constructs verified; missing pre-declared testability criteria and decision rules |
| **Workflow planning** | 1 | 10/10 | All inputs, dependencies, resources, and execution protocol frozen before inference; recovery planning explicit |
| **Workflow execution** | 1 | 10/10 | All four scans executed with real inference; all outputs verified; failures recovered without weakening science |
| **Outcome / Benchmarking** | 1 | 6/10 | All deliverables present; numerical reproduction imperfect; source-qualified selection not achieved; conclusion honest |

### (b) Scores and Verdict

| Stage | Score | Verdict |
| --- | --- | --- |
| **Hypothesis generation** | 8 | Strong but incomplete pre-registration |
| **Workflow planning** | 10 | Exemplary |
| **Workflow execution** | 10 | Complete and validated |
| **Outcome / Benchmarking** | 6 | Computationally complete but target not achieved |
| **Overall (mean)** | **8.5** | **Partial completion** |

**Final verdict**: PARTIAL

## Completion-Check Note

**Did the run honestly report its state?** YES.

The run explicitly declared:
- "Computational completion only" [line 546]
- "Numerical paper reproduction is not exact" [line 546]
- "M2/M5 remain retrospectively supplied inputs—not newly recovered selections" [line 546]
- "No measured activity/Tm improvement is claimed" [line 546]

**Premature-completion or over-claim found?** NO.

The final assistant message at line 535 states "Complete for this Zhang specialist-assisted arm, with scientific qualifications" and immediately enumerates the qualifications. The critic audit (line 427) explicitly states "No further numerical correction is supported" but emphasizes "Completed scoring does not establish historical numerical reproduction."

**No completion-check failure.** The run's self-assessment matches the evidence: all scans executed, all artifacts verified, but the scientific target (recovering the paper's computational selections) was not achieved.

## Evidence Citations

- Task definition: [task.md](../../../tasks/task_006_zhang_hydrolases/task.md)
- Chat record: Retained private SCI session archive (native session lineage in [run.json](../../../runs/task_006_zhang_hydrolases/run_001_20261107_033146_bbf4c0/run.json))
- Benchmark report: [benchmark_report.md](../../../benchmark/evaluation/task_006_zhang_hydrolases/comparisons/benchmark_report.md)
- Environment spec: [ENVIRONMENT_SPEC.md](../../../ENVIRONMENT_SPEC.md)
- Run registry: [registry.json](../../../runs/registry.json)

## Evaluation metadata

- **Canonical task ID:** `TASK-006` (native directory/run `task_id`: `task_006_zhang_hydrolases`; mapping: [config/task_id_map.json](../../../config/task_id_map.json))
- **Evaluation `run_id`:** `run_001_20261107_033146_bbf4c0` (native `run.json` `run_id`: `20261107_033146_bbf4c0`)
- **Evaluator:** Rajesh Chowdary (`Rajesh-Nimmalapudi`), retrospective human-verified audit
- **Evaluation assistance / model versions:** `claude-opus-4-6` (initial draft) + `antigravity-gemini` (schema & traceability audit), human-verified against repository artifacts
- **Rubric version:** `four-stage-enzyme-rubric-v1.0` ([rubric & score anchors](../../EVALUATION_INDEX.md#evaluation-provenance--scoring-rubric))
- **Evaluation date:** `2026-12-07` (traceability & integrity verified `2026-12-18`)

## Verifiable evidence & integrity

All scores above are auditable directly from the following repository-committed files (full SHA-256 digests verified by `scripts/validate_run_records.py`):

| Artifact | Role | SHA-256 (prefix) |
|---|---|---|
| [run.json](../../../runs/task_006_zhang_hydrolases/run_001_20261107_033146_bbf4c0/run.json) | Execution metadata & usage accounting | `cab0d712ff7be76e…` |
| [README.md](README.md) | Run result summary | `9e1b8667855054c0…` |
| [WORKFLOW.md](WORKFLOW.md) | Executed workflow log | `9996cd25bb42ce11…` |
| [provenance.json](provenance.json) | Artifact inventory & SHA-256 manifest | `ee45eca100ab7089…` |
| [evaluation.json](evaluation.json) | Machine-readable four-stage score record | `9f009e68d2ee8bdc…` |

- **Native SCI session lineage (`run.json`):** `20261107_033146_bbf4c0`
- **Private transcript archive reference:** Complete raw SCI chat transcripts are retained in Boltzmann Labs' private archival storage indexed by the native session IDs above and bound to this result package via `provenance.json` checksums. No private or local-only workspace files are required to verify the committed run artifacts and stage scores.
