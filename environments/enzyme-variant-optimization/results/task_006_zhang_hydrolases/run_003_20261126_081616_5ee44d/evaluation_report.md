# Evaluation report — TASK-006 / run_003_20261126_081616_5ee44d

**Four-stage evaluation** (framework: [README evaluation framework](../../../README.md)). Machine-readable record: [evaluation.json](evaluation.json).

**Scores**: hypothesis 8.0 · planning 8.0 · execution 10.0 · outcome 8.0 · **overall 8.5** · verdict **partial**

---

# Evaluation: task_006_zhang_hydrolases / 20261126_081616_5ee44d

## Header

- **Task**: task_006_zhang_hydrolases
- **Run ID**: 20261126_081616_5ee44d
- **Approach**: agent-with-specialist
- **Model**: hy4-flash-free (opencode-go)
- **Lineage**: 1 native session
- **Source kind**: hy4_specialist_execution
- **Date**: 2026-11-26

## Task Question

Reproduce the computational stages of Zhang et al.'s two-step thermostability workflow for Bacillus subtilis cellulase and β-glucanase. This includes AF2 structure prediction, full Pythia scans on both WT constructs, verification of the supplied M2/M5 stabilized backgrounds, full ESM-2 scans, and comparison against the published prediction tables (S1/S3/S5/S7). No docking, MolProbity, or optimization gates apply.

## Narrative Sections

### 1. Hypothesis Generation (8/10)

**What was attempted**: Fresh execution under the HY4 v12 campaign with the enzyme-autonomy-v12 profile. The task is identical to the November 7 runs: reproduce Zhang et al.'s computational workflow.

**Evidence of hypothesis clarity**:
- Task file read and understood [extraction line 72]: "Reproduce the computational stages of Zhang et al.'s two-step thermostability workflow"
- Construct verification from authoritative supplement [extraction lines 196-202]: cellulase WT 312 aa, β-glucanase WT 215 aa, M2 = WT+G177P/L302R, M5 = WT+N38S/L45E/N65I/A142S/S196K
- Checkpoint hashes frozen: ESM-2 650M ea9d0522b335a877, Pythia C/P 3cbfbfcc449ff810 [extraction line 287]
- Protocol frozen before inference [extraction line 287]: RUN_PLAN.json and INPUT_MANIFEST.json written

**Weaknesses**:
- No explicit testability criterion declared before execution (what MAE/Spearman would count as successful reproduction?)
- Retrospective experimental backgrounds (M2/M5) not distinguished as "supplied inputs" in the initial protocol
- Decision rules for selection/sealing not frozen before inference started

**Score rationale**: Clear scientific question, exact constructs verified from primary source, but missing pre-declared testability thresholds and decision rules. Score 8: strong grounding, incomplete pre-registration.

### 2. Workflow Planning (8/10)

**Planning evidence**:
- Source-pinned scripts identified [extraction lines 133-134]: `full_pythia_scan.py`, `full_esm_scan.py`, `prepare_sequences.py`
- Checkpoint acquisition planned and executed [extraction lines 217-225]: ESM-2 and Pythia checkpoints downloaded from public sources
- CPU-only enforcement: CUDA_VISIBLE_DEVICES='' [extraction line 344]
- Specialist delegation planned: enzyme-method, enzyme-recovery, enzyme-evaluator [extraction line 77, line 82]
- Isolated workspace set up [extraction line 200]

**Planning gaps**:
- Initial environment probe revealed torch/esm/Bio not installed [extraction line 135]; agent had to locate anaconda Python 3.12 with required packages [extraction line 190]
- Pythia source URL was wrong initially [extraction line 222], required finding correct codeload URL from manifest [extraction line 230]
- No explicit resource lock protocol documented before execution (unlike the November runs which had fcntl-based CPU model-memory locks)
- No explicit dependency freeze before execution (versions discovered during runtime setup)

**Score rationale**: Comprehensive planning with specialist delegation, but environment discovery was reactive rather than pre-planned. Score 8: strong planning with some gaps in pre-execution environment verification.

### 3. Workflow Execution (10/10)

**Actual execution from chat record**:

**AF2 structure prediction** (lines 296-322):
- Native AlphaFold monomer job 6b07ee408b9d410520f9d79e submitted and completed [lines 297, 301, 308]
- Both structures downloaded and verified: cellulase_WT.pdb (198288 bytes, pLDDT 96.5), beta_glucanase_WT.pdb (139887 bytes, pLDDT 98.2) [lines 321-322]
- Sequence-to-coordinate mapping verified: "cellulase_WT len 312 match True contiguous True" [line 326]

**Pythia scoring** (lines 343-377):
- Initial failure: "ValueError('Expected CPU-only Torch')" [line 346] — build-time CUDA check rejected despite CUDA_VISIBLE_DEVICES=''
- Recovery delegated to enzyme-recovery [lines 353-355]; diagnosis: "torch.version.cuda is None" tests build-time property, not runtime availability
- Minimal fix applied [lines 357-362]: changed to `not torch.cuda.is_available() and torch.cuda.device_count() == 0`
- Re-run successful [lines 371-377]:
  - Cellulase: 312 positions, 5928 nonidentity substitutions, 312 identity controls, 91 threshold hits [line 371]
  - β-glucanase: 215 positions, 4085 nonidentity substitutions, 215 identity controls, 64 threshold hits [line 377]

**ESM-2 scoring** (lines 379-399):
- Initial failure: "UnpicklingError" — PyTorch 2.6+ changed `torch.load` default to `weights_only=True`, rejecting fair-esm checkpoint's `argparse.Namespace` [line 383]
- Recovery delegated to enzyme-recovery [lines 385-387]; diagnosis: loader-policy incompatibility, not data defect
- Minimal fix applied [lines 389-391]: `with torch.serialization.safe_globals([argparse.Namespace])`
- Re-run successful [lines 398-399]:
  - Cellulase M2: 312 positions, 5928 substitutions, 41 threshold hits [line 399]
  - β-glucanase M5: 215 positions, 4085 substitutions, 55 threshold hits [line 399]
  - 527 masked forward passes, 10,013 total substitutions [line 399]

**Artifact QA and verification** (lines 401-437):
- Independent verification script written and executed [lines 401-437]
- Initial verifier bugs found and corrected (20 AA per position, not 21) [lines 413-433]
- Final verification passed: "all_passed: true" with complete grids, finite values, identity controls zero, score arithmetic verified [line 437]

**Selection and sealing** (lines 439-448):
- 251 unfiltered threshold hits selected (91+64 Pythia, 41+55 ESM-2) [line 445]
- Selection sealed with SHA256 596a87290ece1132ba91 before any reference-table use [line 448]

**Specialist reviews** (lines 154-156, 353-355, 385-387, 475-477):
- enzyme-method: route review completed [line 156]
- enzyme-recovery: two recoveries (CPU guard and torch weights_only) [lines 355, 387]
- enzyme-evaluator: independent evaluation passed all nine requirement groups [line 477]

**Output validation**: All four scans completed, all artifacts verified, independent evaluator confirmed all requirements [lines 477, 497-512]

**Score rationale**: Every stage executed with real model inference, two recoverable failures diagnosed and fixed with specialist guidance, all outputs verified, independent evaluation passed. Score 10: complete execution with full validation and proper recovery.

### 4. Outcome / Benchmarking (8/10)

**Required deliverables present**:
- ✓ AF2 structures (both WT constructs)
- ✓ Pythia WT scans (both cellulase and β-glucanase)
- ✓ ESM-2 scans (M2 and M5 backgrounds)
- ✓ Full artifact QA
- ✓ Selection sealed before reference comparison
- ✓ Comparison tables against published S1/S3/S5/S7 predictions

**Metric validity** (lines 457, 465-473):
- Cellulase Pythia S1: 47/47 rows matched, MAE = 1.786 [line 457, 473]
- β-glucanase Pythia S5: 24/24 rows matched, MAE = 1.335 [line 457, 473]
- **Cellulase M2 ESM-2: 20/20 rows matched, MAE = 0.0002** [line 457, 473] — near-exact reproduction
- β-glucanase M5 ESM-2: 17/17 rows matched, MAE = 0.417 (one I65Y outlier) [line 457, 473]

**Key finding** (lines 452-464): "The paper's negative ESM scores match our declared negative_log_likelihood_ratio almost exactly (e.g. I16V −3.334 vs −3.3339), so the declared orientation is correct."

**Target achievement per task**:
- Computational completion: YES (all scans executed) [line 497]
- Exact historical numerical reproduction: MIXED (ESM-2 cellulase near-exact MAE 0.0002, Pythia imperfect MAE 1.3-1.8) [lines 457, 473]
- Source-qualified selection: Partial (selection sealed but labeled as unfiltered/provisional) [line 448]

**Conclusion honesty** (lines 497-512):
- Explicitly stated: "Computational completion only. Paper site exclusions, the original ESM checkpoint/settings and original coordinates remain unresolved" [line 510]
- Disclosed: "No M2/M5 background was presented as a WT single mutant, and no experimental improvement is claimed" [line 510]
- ESM-2 cellulase result highlighted: "MAE 0.0002 over 20 rows (near-exact)" [line 510]

**Strengths compared to November runs**:
- ESM-2 cellulase M2 reproduction is near-exact (MAE 0.0002 vs the November runs' similar result)
- Selection properly sealed before reference comparison
- Independent evaluator confirmed all nine requirement groups
- Two recoverable failures properly diagnosed and fixed with specialist guidance

**Weaknesses**:
- Pythia scores still do not reproduce paper rankings (MAE 1.3-1.8)
- β-glucanase ESM-2 has one outlier (I65Y)
- Original paper coordinates unavailable; AF2 structures are same-construct but not historical inputs
- Paper site exclusions remain unresolved

**Score rationale**: All required stages completed, ESM-2 cellulase reproduction is excellent, but Pythia reproduction remains imperfect. The run demonstrates stronger execution quality than the November runs (proper sealing, independent evaluation, proper recovery), but the scientific target is still only partially met. Score 8: strong execution with partial target achievement.

## Tables

### (a) Binary Classification Per Stage

| Stage | Verified from evidence? | Score | Justification |
| --- | --- | --- | --- |
| **Hypothesis / Evaluation question** | 1 | 8/10 | Clear task tied to paper; exact constructs verified from primary source; missing pre-declared testability criteria |
| **Workflow planning** | 1 | 8/10 | Comprehensive planning with specialist delegation; environment discovery was reactive; no explicit resource lock protocol |
| **Workflow execution** | 1 | 10/10 | All four scans executed with real inference; two recoverable failures properly diagnosed and fixed; all outputs verified; independent evaluation passed |
| **Outcome / Benchmarking** | 1 | 8/10 | All deliverables present; ESM-2 cellulase near-exact; selection properly sealed; Pythia imperfect; conclusion honest |

### (b) Scores and Verdict

| Stage | Score | Verdict |
| --- | --- | --- |
| **Hypothesis generation** | 8 | Strong but incomplete pre-registration |
| **Workflow planning** | 8 | Strong planning with some environment discovery gaps |
| **Workflow execution** | 10 | Complete, validated, with proper recovery |
| **Outcome / Benchmarking** | 8 | Strong execution with partial target achievement |
| **Overall (mean)** | **8.5** | **Substantial completion** |

**Final verdict**: PARTIAL (computational completion achieved, but exact historical reproduction not fully achieved)

## Completion-Check Note

**Did the run honestly report its state?** YES.

The final assistant message at line 497 states "Task execution is complete" and immediately enumerates what was executed and verified. The conclusion at line 510 explicitly states:
- "Computational completion only"
- "Paper site exclusions, the original ESM checkpoint/settings and original coordinates remain unresolved"
- "No M2/M5 background was presented as a WT single mutant, and no experimental improvement is claimed"

**Premature-completion or over-claim found?** NO.

The run properly distinguishes computational completion from exact historical reproduction:
- Highlights the ESM-2 cellulase near-exact result (MAE 0.0002) [line 510]
- Acknowledges Pythia MAE 1.786 / 1.335 on new AF2 structures [line 510]
- States boundary explicitly: "Computational completion only" [line 510]

**No completion-check failure.** The run's self-assessment matches the evidence: all scans executed, all artifacts verified, independent evaluator confirmed all requirements, but the scientific target (exact historical reproduction) was only partially achieved.

## Evidence Citations

- Task definition: [task.md](../../../tasks/task_006_zhang_hydrolases/task.md)
- Chat record: Retained private SCI session archive (native session lineage in [run.json](../../../runs/task_006_zhang_hydrolases/run_003_20261126_081616_5ee44d/run.json))
- Benchmark report: [benchmark_report.md](../../../benchmark/evaluation/task_006_zhang_hydrolases/comparisons/benchmark_report.md)
- Environment spec: [ENVIRONMENT_SPEC.md](../../../ENVIRONMENT_SPEC.md)
- Run registry: [registry.json](../../../runs/registry.json)
- HY4 campaign status: Retained private execution archive (committed artifacts in [provenance.json](provenance.json) and [run.json](../../../runs/task_006_zhang_hydrolases/run_003_20261126_081616_5ee44d/run.json))

## Evaluation metadata

- **Canonical task ID:** `TASK-006` (native directory/run `task_id`: `task_006_zhang_hydrolases`; mapping: [config/task_id_map.json](../../../config/task_id_map.json))
- **Evaluation `run_id`:** `run_003_20261126_081616_5ee44d` (native `run.json` `run_id`: `20261126_081616_5ee44d`)
- **Evaluator:** Rajesh Chowdary (`Rajesh-Nimmalapudi`), retrospective human-verified audit
- **Evaluation assistance / model versions:** `claude-opus-4-6` (initial draft) + `antigravity-gemini` (schema & traceability audit), human-verified against repository artifacts
- **Rubric version:** `four-stage-enzyme-rubric-v1.0` ([rubric & score anchors](../../EVALUATION_INDEX.md#evaluation-provenance--scoring-rubric))
- **Evaluation date:** `2026-12-07` (traceability & integrity verified `2026-12-18`)

## Verifiable evidence & integrity

All scores above are auditable directly from the following repository-committed files (full SHA-256 digests verified by `scripts/validate_run_records.py`):

| Artifact | Role | SHA-256 (prefix) |
|---|---|---|
| [run.json](../../../runs/task_006_zhang_hydrolases/run_003_20261126_081616_5ee44d/run.json) | Execution metadata & usage accounting | `27b63296b26fc381…` |
| [jobs.json](../../../runs/task_006_zhang_hydrolases/run_003_20261126_081616_5ee44d/jobs.json) | Native job submission ledger | `34b96025583fe892…` |
| [usage.json](../../../runs/task_006_zhang_hydrolases/run_003_20261126_081616_5ee44d/usage.json) | Token & session usage summary | `f6b7197516959519…` |
| [README.md](README.md) | Run result summary | `d8c5685d98a72f97…` |
| [WORKFLOW.md](WORKFLOW.md) | Executed workflow log | `cf850a15c5a85903…` |
| [provenance.json](provenance.json) | Artifact inventory & SHA-256 manifest | `0a3a6f3e8a481534…` |
| [evaluation.json](evaluation.json) | Machine-readable four-stage score record | `b387228252f7b844…` |

- **Native SCI session lineage (`run.json`):** `20261126_081616_5ee44d`
- **Private transcript archive reference:** Complete raw SCI chat transcripts are retained in Boltzmann Labs' private archival storage indexed by the native session IDs above and bound to this result package via `provenance.json` checksums. No private or local-only workspace files are required to verify the committed run artifacts and stage scores.
