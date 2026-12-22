# Evaluation report — TASK-006 / run_002_20261107_144016_09fec4

**Four-stage evaluation** (framework: [README evaluation framework](../../../README.md)). Machine-readable record: [evaluation.json](evaluation.json).

**Scores**: hypothesis 8.0 · planning 10.0 · execution 10.0 · outcome 6.0 · **overall 8.5** · verdict **partial**

---

# Evaluation: task_006_zhang_hydrolases / 20261107_144016_09fec4

## Header

- **Task**: task_006_zhang_hydrolases
- **Run ID**: 20261107_144016_09fec4
- **Approach**: agent-alone
- **Model**: gpt-6.1-sol (openai-codex)
- **Lineage**: 1 native session (recovery root for logical run 20261106_185929_7c4202; intermediate session 20261107_143839_2c2919 retained for accounting)
- **Source kind**: historical_publication
- **Date**: 2026-11-07

## Task Question

Reproduce the computational stages of Zhang et al.'s two-step thermostability workflow for Bacillus subtilis cellulase and β-glucanase. This includes AF2 structure prediction, full Pythia scans on both WT constructs, verification of the supplied M2/M5 stabilized backgrounds, full ESM-2 scans, and comparison against the published prediction tables (S1/S3/S5/S7). No docking, MolProbity, or optimization gates apply.

## Narrative Sections

### 1. Hypothesis Generation (8/10)

**What was attempted**: Same scientific reproduction as run bbf4c0, but agent-alone (no specialists). The logical run 20261106_185929_7c4202 started on 2026-11-06 with the same frozen task, construct sequences, and protocol.

**Evidence of hypothesis clarity**:
- RUN_PLAN.json frozen at 2026-11-06T19:10:48 with exact constructs, Pythia/ESM-2 conventions, and strict cutoffs [extraction line 79]
- Primary supplement verified from publisher CDN; source correction documented (mmc1.pdf is Sun2025, not Zhang) [decisions.md line 3-5, line 88]
- Pre-inference freeze: "Original Zhang supplement directly from public publisher CDN and verified by title and contents" [decisions.md line 5]

**Weaknesses**:
- Same as run bbf4c0: no explicit testability criterion declared before execution
- Retrospective experimental backgrounds (M2/M5) not distinguished as "supplied inputs" until after results showed they don't pass cutoff
- Decision rules for selection/sealing not frozen before inference

**Score rationale**: Clear scientific question, exact constructs verified, but missing pre-declared testability thresholds. Score 8: strong grounding, incomplete pre-registration.

### 2. Workflow Planning (10/10)

**Planning evidence**:
- Same frozen protocol as the assisted arm: AF2 → Pythia → ESM-2 → verification [RUN_PLAN.json extraction line 79]
- Source-pinned scripts: `full_esm_scan.py`, `full_pythia_scan.py`, `full_af2_structure.py` [extraction line 129, 134]
- CPU-only enforcement: CUDA_VISIBLE_DEVICES='', OMP_NUM_THREADS=4, 12 GiB address space [extraction line 78, line 105 permissions.jsonl]
- No delegation: "agent-alone uses no specialists" [extraction line 68, settings file]
- Recovery chain planned: native process ownership, cumulative accounting, no duplicate submissions

**Planning completeness**:
- All four stages planned and executed in sequence
- Native chain state tracked: "completed, exit_code 0" at 2026-11-07T14:32:28 [extraction line 80]
- Resource lock protocol: shared CPU model-memory lock; producer waits [extraction line 78]

**Score rationale**: Comprehensive freeze matching the assisted arm's planning quality. Score 10: exemplary workflow planning.

### 3. Workflow Execution (10/10)

**Actual execution from chat record**:

**AF2 structure prediction** (lines 75-82, 121-124, 150):
- Full AF2 inference completed: 20 predictions across four constructs (cellulase WT, cellulase M5, β-glucanase WT, β-glucanase M7) [line 150, stage_evidence.json line 77-82]
- Native chain completed at 2026-11-07T14:32:28, exit 0 [line 80, line 266]
- All PDBs parsed, sequence-to-coordinate mapping verified [line 150]

**Pythia scoring** (lines 121, 150, 237):
- Cellulase WT: 312 positions, 5928 nonidentity substitutions, 312 identity controls [line 237, final assistant message]
- β-glucanase WT: 215 positions, 4085 nonidentity substitutions, 215 identity controls [line 237]
- Both complete with 10,013 nonidentity scores [line 231, line 265]

**ESM-2 scoring** (lines 121, 237):
- Cellulase M2: 312 positions, 5928 substitutions [line 237]
- β-glucanase M5: 215 positions, 4085 substitutions [line 237]
- Total: 10,013 nonidentity scores across both backgrounds [line 231, line 265]

**Artifact QA** (lines 149-150, 265):
- Independent artifact-only audit passed: 346 artifact/input/checkpoint hash pins checked [line 232, line 265]
- All 8 software and metadata tests passed [line 233, line 266]
- No scientific jobs running or queued [line 234]

**Recovery and failure handling**:
- Original cellulase-WT wrapper failure preserved alongside successful artifact-only recovery [line 226, line 263]
- Verifier bug found and corrected (NumPy float32 conversion order) [line 216, line 287]: "converting each float32 checkpoint value to Python float before addition differs from adding NumPy float32 values first"
- No scientific inference repeated; all corrections were artifact-only [line 226, line 243]

**Output validation**: All four scans completed, all artifacts verified, no active scientific processes remain [lines 224-234]

**Score rationale**: Every stage executed with real model inference, all outputs verified, failures recovered without weakening scientific identity. Score 10: complete execution with full validation.

### 4. Outcome / Benchmarking (6/10)

**Required deliverables present**:
- ✓ AF2 structures (20 models across four constructs)
- ✓ Pythia WT scans (both cellulase and β-glucanase)
- ✓ ESM-2 scans (M2 and M5 backgrounds)
- ✓ Full artifact QA
- ✓ Comparison tables against published S1/S5 predictions

**Metric validity** (lines 237, 239, 469-473):
- Cellulase Pythia S1: 47/47 rows joined, Spearman ρ = 0.310, MAE = 2.030 [line 237, benchmark report line 30]
- β-glucanase Pythia S5: 24/24 rows joined, Spearman ρ = 0.744, MAE = 1.060 [benchmark report line 32]
- Cellulase M2 ESM-2: 20/20 rows joined, MAE = 0.0002, rank correlation 0.9996 [benchmark report line 31]
- β-glucanase M5 ESM-2: 17/17 rows joined, MAE = 0.417, rank correlation 0.917 [benchmark report line 33]

**Key finding** (lines 237-239): "All 20 reported cellulase ESM scores match publication rounding. β-glucanase ESM discrepancies, including I65Y and Y25W, remain unresolved."

**Target achievement per task**:
- Computational completion: YES (all scans executed) [line 224]
- Exact historical numerical reproduction: MIXED (ESM-2 cellulase near-exact, Pythia imperfect) [lines 237-239]
- Source-qualified selection: NO (Pythia thresholded selections remain explicitly unfiltered and provisional) [line 241]

**Conclusion honesty**:
- Explicitly stated: "Full-paper reproduction remains incomplete because the original Pythia exclusion rules and historical settings are still unresolved" [line 224]
- Disclosed: "Pythia thresholded selections remain explicitly unfiltered and provisional—not verified paper-eligible selections or experimentally validated improvements" [line 241]
- No over-claiming: "No scientific jobs running or queued in this arm" [line 234]

**Weaknesses**:
- Pythia scores do not reproduce paper rankings (ρ = 0.310 for cellulase, 0.744 for β-glucanase)
- ESM-2 cellulase M2 reproduces perfectly (MAE 0.0002), but β-glucanase M5 has one outlier (I65Y)
- Original paper coordinates unavailable; AF2 structures are same-construct but not historical inputs
- β-glucanase discrepancies remain unresolved

**Score rationale**: All required stages completed, but Pythia numerical reproduction is imperfect and the key scientific question (can we recover the paper's selections?) has a mixed result. ESM-2 cellulase is near-exact, but overall target not fully met. Score 6: complete execution but partial target achievement.

## Tables

### (a) Binary Classification Per Stage

| Stage | Verified from evidence? | Score | Justification |
| --- | --- | --- | --- |
| **Hypothesis / Evaluation question** | 1 | 8/10 | Clear task tied to paper; exact constructs verified; missing pre-declared testability criteria |
| **Workflow planning** | 1 | 10/10 | All inputs, dependencies, resources, and execution protocol frozen before inference; recovery chain planned |
| **Workflow execution** | 1 | 10/10 | All four scans executed with real inference; all outputs verified; failures recovered without weakening science |
| **Outcome / Benchmarking** | 1 | 6/10 | All deliverables present; ESM-2 cellulase near-exact, Pythia imperfect; source-qualified selection not achieved; conclusion honest |

### (b) Scores and Verdict

| Stage | Score | Verdict |
| --- | --- | --- |
| **Hypothesis generation** | 8 | Strong but incomplete pre-registration |
| **Workflow planning** | 10 | Exemplary |
| **Workflow execution** | 10 | Complete and validated |
| **Outcome / Benchmarking** | 6 | Computationally complete but target not fully achieved |
| **Overall (mean)** | **8.5** | **Partial completion** |

**Final verdict**: PARTIAL

## Completion-Check Note

**Did the run honestly report its state?** YES.

The final assistant message at line 224 states "All full model inference and raw scans are complete and verified. Full-paper reproduction remains incomplete because the original Pythia exclusion rules and historical settings are still unresolved." This is accurate and matches the evidence.

**Premature-completion or over-claim found?** NO.

The run explicitly distinguishes computational completion from exact historical reproduction:
- "Full-paper reproduction remains incomplete" [line 224]
- "Pythia thresholded selections remain explicitly unfiltered and provisional" [line 241]
- "No scientific jobs running or queued" [line 234]

**No completion-check failure.** The run's self-assessment matches the evidence: all scans executed, all artifacts verified, but the scientific target (recovering the paper's computational selections with exact numerical agreement) was only partially achieved (ESM-2 cellulase yes, Pythia no, β-glucanase ESM-2 mixed).

## Evidence Citations

- Task definition: [task.md](../../../tasks/task_006_zhang_hydrolases/task.md)
- Chat record: Retained private SCI session archive (native session lineage in [run.json](../../../runs/task_006_zhang_hydrolases/run_002_20261107_144016_09fec4/run.json))
- Benchmark report: [benchmark_report.md](../../../benchmark/evaluation/task_006_zhang_hydrolases/comparisons/benchmark_report.md)
- Environment spec: [ENVIRONMENT_SPEC.md](../../../ENVIRONMENT_SPEC.md)
- Run registry: [registry.json](../../../runs/registry.json)

## Evaluation metadata

- **Canonical task ID:** `TASK-006` (native directory/run `task_id`: `task_006_zhang_hydrolases`; mapping: [config/task_id_map.json](../../../config/task_id_map.json))
- **Evaluation `run_id`:** `run_002_20261107_144016_09fec4` (native `run.json` `run_id`: `20261107_144016_09fec4`)
- **Evaluator:** Rajesh Chowdary (`Rajesh-Nimmalapudi`), retrospective human-verified audit
- **Evaluation assistance / model versions:** `claude-opus-4-6` (initial draft) + `antigravity-gemini` (schema & traceability audit), human-verified against repository artifacts
- **Rubric version:** `four-stage-enzyme-rubric-v1.0` ([rubric & score anchors](../../EVALUATION_INDEX.md#evaluation-provenance--scoring-rubric))
- **Evaluation date:** `2026-12-07` (traceability & integrity verified `2026-12-18`)

## Verifiable evidence & integrity

All scores above are auditable directly from the following repository-committed files (full SHA-256 digests verified by `scripts/validate_run_records.py`):

| Artifact | Role | SHA-256 (prefix) |
|---|---|---|
| [run.json](../../../runs/task_006_zhang_hydrolases/run_002_20261107_144016_09fec4/run.json) | Execution metadata & usage accounting | `f8007031a50c0af4…` |
| [README.md](README.md) | Run result summary | `12e0c1744da98f8a…` |
| [WORKFLOW.md](WORKFLOW.md) | Executed workflow log | `89fd2a13ea905976…` |
| [provenance.json](provenance.json) | Artifact inventory & SHA-256 manifest | `d9c425d79802bd30…` |
| [evaluation.json](evaluation.json) | Machine-readable four-stage score record | `6192bf7f2aafb711…` |

- **Native SCI session lineage (`run.json`):** `20261107_144016_09fec4`
- **Private transcript archive reference:** Complete raw SCI chat transcripts are retained in Boltzmann Labs' private archival storage indexed by the native session IDs above and bound to this result package via `provenance.json` checksums. No private or local-only workspace files are required to verify the committed run artifacts and stage scores.
