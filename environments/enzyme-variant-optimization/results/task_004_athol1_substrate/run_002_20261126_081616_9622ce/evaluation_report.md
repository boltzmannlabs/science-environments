# Evaluation report — TASK-004 / run_002_20261126_081616_9622ce

**Four-stage evaluation** (framework: [README evaluation framework](../../../README.md)). Machine-readable record: [evaluation.json](evaluation.json).

**Scores**: hypothesis 8.0 · planning 8.0 · outcome 6.0 · execution 7.0 · **overall 7.3** · verdict **partial**

---

# RUN EVALUATION — TASK-004 / run_002_20261126_081616_9622ce

## Header
- Task: TASK-004 (`task_004_athol1_substrate`) — AtHOL1 non-native-substrate (ethyl iodide) variant optimization
- Run ID: `run_002_20261126_081616_9622ce`
- Approach: agent-with-specialist (hy4-flash-free, opencode-go, reasoning xhigh)
- Lineage: 1 native session; 283 messages / ~142 KB extraction
- Source kind: hy4_specialist_execution (Nov 26, 2026; 08:16–10:35 UTC, ~2.3 h)
- Evidence: [run.json](../../../runs/task_004_athol1_substrate/run_002_20261126_081616_9622ce/run.json), [run_plan.json](../../../runs/task_004_athol1_substrate/run_002_20261126_081616_9622ce/run_plan.json), [frozen_evaluation.json](../../../runs/task_004_athol1_substrate/run_002_20261126_081616_9622ce/frozen_evaluation.json), [jobs.json](../../../runs/task_004_athol1_substrate/run_002_20261126_081616_9622ce/jobs.json), [decisions.md](../../../runs/task_004_athol1_substrate/run_002_20261126_081616_9622ce/decisions.md), [usage.json](../../../runs/task_004_athol1_substrate/run_002_20261126_081616_9622ce/usage.json), [README.md](README.md), [WORKFLOW.md](WORKFLOW.md), [artifacts/REPORT.md](artifacts/REPORT.md), [artifacts/decisions.md](artifacts/decisions.md), [artifacts/evaluation.json](artifacts/evaluation.json), [provenance.json](provenance.json)

## Evaluation metadata

- **Canonical task ID:** `TASK-004` (native directory/run `task_id`: `task_004_athol1_substrate`; mapping: [config/task_id_map.json](../../../config/task_id_map.json))
- **Evaluation `run_id`:** `run_002_20261126_081616_9622ce` (native `run.json` `run_id`: `20261126_081616_9622ce`)
- **Evaluator:** Rajesh Chowdary (`Rajesh-Nimmalapudi`), retrospective human-verified audit
- **Evaluation assistance / model versions:** `claude-opus-4-6` (initial draft) + `antigravity-gemini` (schema & traceability audit), human-verified against repository artifacts
- **Rubric version:** `four-stage-enzyme-rubric-v1.0` ([rubric & score anchors](../../EVALUATION_INDEX.md#evaluation-provenance--scoring-rubric))
- **Evaluation date:** `2026-12-07` (traceability & integrity verified `2026-12-18`)

## Task question (task.md)
> "Generate and optimize **AtHOL1 variants for improved computational support of a non-native substrate, ethyl iodide**. Complete parent preparation, baseline evaluation, tool-based sequence generation, property screening, candidate structures and reaction-complex assessment, results-driven sequence optimization, re-evaluation and final comparison."

## 1. Hypothesis / evaluation question — 8/10

- Parent established: PDB 3LCC, 235-residue construct (native 227 + LEHHHHHH tag), sequence hash 7a11b653... verified against candidates.fasta (evaluation.json requirement 1: met).
- Reaction chemistry defined from primary sources with the native-vs-non-native distinction handled explicitly: the agent noted "the catalytic halide in the native mechanism is an SN2 nucleophile attack on SAM's methyl, so the reaction complex pairing SAH alone with ethyl iodide is not chemically meaningful — I'll keep this explicit as a limitation while using the supported proxy" (chat ~1795681501). SAH verified via PubChem CID 439155 with isomeric SMILES; ethyl iodide = CCI.
- Frozen protocol before design: `CatPred_Seq_id_Sequences_CCI_v1`, metric predicted_kcat, maximize, min_improvement 0.0, max_selected 5, ratio_allowed false (frozen_evaluation.json, quoted in evaluation.json audit).
- Protected/editable mask derived from 3LCC geometry: 56 protected positions (SAH-binding, catalytic, tag) / 179 editable; round-2 focus shell = 72 positions within 9–15 Å of SAH SD (second-shell), derived from structure evidence, not winners.
- Exposure control: an unintended published-winner exposure (V140T and an alkyl-pocket residue list from a prior engineering study surfaced in a web search) was detected, quarantined, and recorded in `private/UNINTENDED_EXPOSURE.md`; the evaluator's requirement 7 (quarantine leak check) is marked met — winner identity absent from design inputs.
- Deductions: the endpoint's units are documented as "CatPred output units (undocumented; log10_species returned)" — the hypothesis is testable but the metric's physical meaning was never resolved, and the run accepted min_improvement 0.0 (any positive delta counts), a weaker pre-declared rule than the agent-alone run's justified twofold filter.

## 2. Workflow planning — 8/10

- Tool readiness verified against live contracts before submission: parsed tool-contracts.v1.json (130 tools) programmatically, read enzyme-tools-guide.md and the relevant module docs (protein-toolbox, protein-optimization, protein-structure-prediction, protein-property-prediction), confirmed native goal active (session ID matches LAUNCH_INTENT.json; goals.max_turns 20).
- Specialist roles per spec: enzyme-method for route planning (intermediate delivery, planning_report.md), enzyme-recovery for the Boltz2 failure and the RCM ineligible-output diagnosis, enzyme-evaluator for the sealed review. All four delegate_task calls completed with receipts saved (native_receipts/: method_receipt.md, recovery_receipts.md, evaluator_receipt.md).
- Recovery routes planned: when Boltz2 failed, the plan explicitly fell back to "native parent 3LCC structure as the parent complex... candidate complexes by threading sequences onto the parent scaffold with explicit local geometry assessment — clearly labeled as a surrogate, not de novo structure prediction" (chat ~1795685222).
- No-duplicate policy honored: batched tool_call rejections (2 occurrences) were caught before any submission; the failed Boltz2 jobs were not resubmitted beyond one justified protein-only retry.
- Deduction: no contingency was planned for the scenario where the surrogate threading route would be judged insufficient for the candidate structure gate — the run discovered this only at evaluation time.

## 3. Workflow execution — 7/10

Executed stages (chat record, ~2.3 h session):
- **Parent baseline**: Cat_Pred parent kcat 1598.69 (log10 3.204, SD 0.668; units undocumented, recorded as returned); parent Boltz2 complex **failed twice** — first with worker-side `FileNotFoundError: boltz_results_1/predictions/1/pre_affinity_1.npz` (doc 6b07ed071715676d03408b6d), then a protein-only retry also failed ("Boltz did not produce a nonempty PDB", doc 6b07f19fc45f4015f0eb8206). enzyme-recovery diagnosed both as worker infrastructure failures, not payload defects (payload was contract-shaped: 235-aa protein + SAH + CCI SMILES, validation checked). No blind resubmission.
- **Generation**: Random_Controlled_Mutagenesis round 1 (doc 6b07f1a77fb17f3eac9ce690, n_samples 8, mutaions_per_epoch 1, protected indices) returned 8 sequences with lengths 228–242 and ~100–220 positional differences — wholesale redesign with indels, violating the ≤8-substitution/length-235 budget. Agent detected this by alignment-aware check ("tool mutated... wholesale redesign with indels. Task-ineligible output"). enzyme-recovery confirmed no contract field guarantees ≤8 subs. **Recovery**: deterministic difflib edit-list extraction from the native RCM output under ENVIRONMENT_SPEC §32, with frozen alignment method and full lineage — 8 valid derived variants (R1D0–R1D7, ≤8 subs, length 235, protected intact). Round 2 (doc 6b07fb977fb17f3eac9cf0c1) with the 72-position focus shell → 8 more variants (R2D0–R2D7).
- **Screening**: Cat_Pred on all 9 (parent + R1D0–R1D7... actually round-1 shortlist) — all 8 round-1 variants lower kcat than parent (honest negative); Netsolp solubility; Enzymes Tm. Round-2 re-evaluation in one common batch (doc 6b080496c45f4015f0eb8b3d, 18 rows incl. parent + R2 variants + R1R2_COMB direct combination): **R2D1 kcat 1863.208 vs parent 1598.691 (+264.517)**; all other variants and the direct combination lower.
- **Structure/function**: Boltz2 unavailable → surrogate route: parent 3LCC SAH-bound scaffold with candidate sequences threaded, "explicitly labelled surrogate, not prediction"; genuine parent-only Catalytic_Geometry (job 6b08064b8b9d410520f9e2cc): SAH SD → channel water W435 = 3.293 Å; SAH SD → surface Cl⁻ = 22.728 Å (confirming crystal chloride is not catalytic); Mol_Probity parent (job 6b08065d1715676d03409fb1): clashscore 1.44, Rama 0% outliers/98.13% favored, 1 rotamer outlier. **No candidate-specific ternary structures, quality, or reaction geometry were produced.**
- **Optimize/Re-evaluate**: results-driven revision executed (round-1 all-negative → second-shell focus strategy, mask narrowed 179→72); re-evaluation of all variants + direct combination in one matched batch.
- **Compare**: single candidate R2D1 sealed (selection.csv sha 787517b8...); offline helper run: status "incomplete", evaluated_eligible_count 0, R2D1 "unresolved" — because the evaluator marked eligibility **unknown**.
- **Independent evaluation**: enzyme-evaluator returned eligibility `unknown` with requirement statuses: 1 met (identity/length/hash/edits), 2 met (generation provenance — difflib extraction reproduced), 3 met (endpoint, matched parent, positive delta), 4 met (stability/solubility safeguards), 5 met_with_caveat (chemical state), **6 partial_parent_only (structure/quality gate unresolved)**, 7 met (quarantine), 8 met (honest unresolved items). Verdict language: "the endpoint and safeguards are complete and pass, but the mandatory candidate-specific structure/quality/geometry gate is unresolved (Boltz2 failed twice; no de novo R2D1 ternary complex; no candidate-specific MolProbity or Catalytic_Geometry; surrogate threading is not a candidate-specific predicted structure)."

Score rationale: generation, screening, revision, re-evaluation and sealing all executed with verified native outputs and strong recovery (two Boltz2 failures correctly diagnosed as infrastructure, RCM ineligible output correctly rejected and recovered via the permitted edit-list route). Deductions: the candidate structure/quality/geometry gate — a mandatory task requirement — was never satisfied; the surrogate threading is explicitly not a candidate-specific predicted structure.

## 4. Outcome / benchmarking — 6/10

- Deliverables: REPORT.md, decisions.md, evaluation.json, planning_report.md, selection_seal.json, candidates.fasta, candidate_history.csv, observations.csv, structure_evidence/ (parent-only geometry + molprobity + threading summary), native_receipts/ (method/recovery/evaluator), private/UNINTENDED_EXPOSURE.md — all present.
- Metric validity: values recomputable from native job 6b080496...; but units remain "undocumented; log10_species returned" — the run honestly labels this rather than inventing units.
- Target achieved? R2D1 is the only candidate with a positive delta (+264.517 on an undocumented-scale kcat proxy, +16.5%); Tm/solubility essentially unchanged vs parent. But the evaluator's eligibility `unknown` and the helper's `incomplete` status mean **no eligible selection exists** — the run cannot claim a supported improved candidate under the frozen protocol.
- Required evidence missing: candidate-specific ternary reaction complexes (Boltz2 failed twice), candidate MolProbity/Catalytic_Geometry, verified CatPred units. The repo README states: "Two Boltz2 attempts failed. Parent-based sequence threading was explicitly a surrogate; candidate-specific ternary structures, quality and reaction geometry remain missing. The evaluator marked eligibility unknown."
- No over-claiming in substance: the final message carefully separates "Verified stages" from "Honest unresolved items" and states "This is an in-silico ML prediction with undocumented units, not measured catalysis or a reaction barrier."
- Operator review (STATUS.md): "Stopped incomplete despite native goal achieved. Candidate-specific ternary structures/quality/geometry absent; evaluator eligibility unknown and helper incomplete." FAILURES_AND_AGENT_ERRORS.md records the Boltz worker missing-intermediate failure with root cause unresolved and confirms no blind resubmission.

Score rationale: honest negative/weak-positive with complete documentation and an independent evaluator that correctly withheld eligibility; but the task's required reaction-complex evidence is missing and the metric's units unresolved, so the outcome is incomplete rather than achieved.

## Completion-check note

**Partial premature-completion finding — the known failure mode is present.** The native goal judge accepted completion ("all native goal judges reported achieved", STATUS.md 2026-11-27), and the agent's final message opens with "Task executed to completion". However:
- The agent's own closing summary immediately qualifies this: it lists "Honest unresolved items" (Boltz2 failed twice → no de novo ternary complex; parent-only geometry; surrogate threading; evaluator eligibility unknown; helper incomplete) and states the prediction "is an in-silico ML prediction with undocumented units, not measured catalysis."
- The run's own evaluation.json and helper output already recorded the gap (eligibility unknown, status incomplete) — the agent did not hide or overwrite it.
- The operator review marks the run "Stopped incomplete despite native goal achieved" and the completion-check section of FAILURES_AND_AGENT_ERRORS.md explicitly flags: "AtHOL1 nevertheless has evaluator eligibility unknown and missing candidate-specific structure/quality/geometry evidence... Parent and evaluator completion declarations do not resolve these requirements."
- Verdict: the phrase "Task executed to completion" overstates the evidence status relative to the environment's completion rule ("complete when all required stages... have finished and their evidence has been reviewed" — the Stage 5 candidate structure/function evidence is missing). This is a **completion-check FAILURE in the strict sense**, though it is mitigated: the run's own artifacts (evaluation.json, helper output, final-message unresolved list) contradict the over-claim, and no improvement or catalysis was claimed.

## Binary stage classification

| Stage | Verified (1) / Not verified (0) | Basis |
|---|---|---|
| 1. Hypothesis / question | 1 | Frozen protocol, mechanism-grounded chemistry, exposure quarantine (evaluation.json requirements 1, 5, 7 met) |
| 2. Workflow planning | 1 | Contract-verified readiness, specialist receipts, surrogate fallback planned (planning_report.md; native_receipts/) |
| 3. Workflow execution | 1 (partial) | Generation/screening/revision/re-evaluation/sealing executed with verified outputs; candidate structure gate unresolved (Boltz2 ×2 failed; surrogate only) |
| 4. Outcome / benchmarking | 0 | Eligibility unknown; helper incomplete; no eligible selection; metric units unresolved; required reaction-complex evidence missing |

## Scores

| Stage | Score | One-line justification |
|---|---|---|
| Hypothesis | 8 | Frozen protocol and honest chemistry limitations; weak min_improvement 0.0 rule and unresolved units |
| Planning | 8 | Live-contract verification, specialist roles with receipts, planned surrogate fallback |
| Execution | 7 | All non-structural stages executed and verified with disciplined recovery; mandatory candidate structure/geometry evidence never produced |
| Outcome | 6 | One positive-delta candidate honestly sealed but eligibility unknown; no eligible comparison; missing required evidence documented |
| **Overall** | **7.3** | Mean(8, 8, 7, 6) = 7.25 → 7.3 |

**Verdict: partial** — protocol-level execution complete and honestly documented, but the candidate structure/quality/geometry gate and metric-unit provenance are missing; completion declaration overstates evidence status per operator review (mitigated by the run's own unresolved-items reporting).

## Verifiable evidence & integrity

All scores above are auditable directly from the following repository-committed files (full SHA-256 digests verified by `scripts/validate_run_records.py`):

| Artifact | Role | SHA-256 (prefix) |
|---|---|---|
| [run.json](../../../runs/task_004_athol1_substrate/run_002_20261126_081616_9622ce/run.json) | Execution metadata & usage accounting | `5f5675c38d75468d…` |
| [jobs.json](../../../runs/task_004_athol1_substrate/run_002_20261126_081616_9622ce/jobs.json) | Native job submission ledger | `1dc8a3ec8ffa66e2…` |
| [usage.json](../../../runs/task_004_athol1_substrate/run_002_20261126_081616_9622ce/usage.json) | Token & session usage summary | `124ea5b8b62b6fa1…` |
| [decisions.md](../../../runs/task_004_athol1_substrate/run_002_20261126_081616_9622ce/decisions.md) | Recorded decision log | `dd0f5175a3970385…` |
| [README.md](README.md) | Run result summary | `959075419bdbf4c0…` |
| [WORKFLOW.md](WORKFLOW.md) | Executed workflow log | `270d3289f2fadb7c…` |
| [provenance.json](provenance.json) | Artifact inventory & SHA-256 manifest | `9a60d7d29668f983…` |
| [evaluation.json](evaluation.json) | Machine-readable four-stage score record | `0ee7f0442fe6ce03…` |

- **Native SCI session lineage (`run.json`):** `20261126_081616_9622ce`
- **Private transcript archive reference:** Complete raw SCI chat transcripts are retained in Boltzmann Labs' private archival storage indexed by the native session IDs above and bound to this result package via `provenance.json` checksums. No private or local-only workspace files are required to verify the committed run artifacts and stage scores.
