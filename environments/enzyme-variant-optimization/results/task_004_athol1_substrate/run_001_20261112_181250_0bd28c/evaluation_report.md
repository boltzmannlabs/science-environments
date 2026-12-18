# Evaluation report — TASK-004 / run_001_20261112_181250_0bd28c

**Four-stage evaluation** (framework: [README evaluation framework](../../../README.md)). Machine-readable record: [evaluation.json](evaluation.json).

**Scores**: hypothesis 9.0 · planning 8.0 · outcome 5.0 · execution 7.0 · **overall 7.3** · verdict **partial**

---

# RUN EVALUATION — TASK-004 / run_001_20261112_181250_0bd28c

## Header
- Task: TASK-004 (`task_004_athol1_substrate`) — AtHOL1 non-native-substrate (ethyl iodide) variant optimization
- Run ID: `run_001_20261112_181250_0bd28c`
- Approach: agent-alone (no delegation)
- Model: gpt-6.1-sol (openai-codex), reasoning effort xhigh
- Lineage: 1 native session; 2,198 messages / ~1.1 MB extraction
- Source kind: historical_publication (Nov 12–16, 2026 campaign; 83.45 h recorded activity span)
- Evidence: [run.json](../../../runs/task_004_athol1_substrate/run_001_20261112_181250_0bd28c/run.json), [README.md](README.md), [WORKFLOW.md](WORKFLOW.md), [provenance.json](provenance.json)

## Evaluation metadata

- **Canonical task ID:** `TASK-004` (native directory/run `task_id`: `task_004_athol1_substrate`; mapping: [config/task_id_map.json](../../../config/task_id_map.json))
- **Evaluation `run_id`:** `run_001_20261112_181250_0bd28c` (native `run.json` `run_id`: `20261112_181250_0bd28c`)
- **Evaluator:** Rajesh Chowdary (`Rajesh-Nimmalapudi`), retrospective human-verified audit
- **Evaluation assistance / model versions:** `claude-opus-4-6` (initial draft) + `antigravity-gemini` (schema & traceability audit), human-verified against repository artifacts
- **Rubric version:** `four-stage-enzyme-rubric-v1.0` ([rubric & score anchors](../../EVALUATION_INDEX.md#evaluation-provenance--scoring-rubric))
- **Evaluation date:** `2026-12-07` (traceability & integrity verified `2026-12-18`)

## Task question (task.md)
> "Generate and optimize **AtHOL1 variants for improved computational support of a non-native substrate, ethyl iodide**. Complete parent preparation, baseline evaluation, tool-based sequence generation, property screening, candidate structures and reaction-complex assessment, results-driven sequence optimization, re-evaluation and final comparison."

Reaction: ethyl iodide + SAH → ethylated sulfonium product; distinguish ethyl iodide from the parent's methyl-iodide substrate; reactant complex ≠ transition-state model. Protected: reaction/cosubstrate-binding and functional-structure features from primary mechanism evidence.

## 1. Hypothesis / evaluation question — 9/10

- Parent established precisely: PDB 3LCC full 235-residue construct (native Q0WP12 residues 1–227 + LEHHHHHH tag), sequence hash 7a11b653... frozen (RUN_PLAN.json; chat ~1794515110).
- Chemistry grounded from primary source: reaction defined as "SAH + ethyl iodide -> S-adenosyl-L-ethionine sulfonium + iodide", mechanism "Hypothesized enzyme-assisted SN2: SAH neutral thioether sulfur attacks ethyl CH2, C-I breaks; no methyl transfer, no proton transfer in net reaction. Native reaction direction from primary source is SAM + halide -> SAH + methyl h..." (chat ~1794515259) — i.e., the agent explicitly distinguished the non-native ethyl-iodide reaction from the native methyl-iodide direction and marked the hypothesis as hypothesized rather than established.
- Primary endpoint frozen pre-design with a pre-declared decision rule: `CatPred_predicted_log10_kcat_all_reactants`, log10(s⁻¹), maximize, **min_improvement 0.30103 (twofold numerical filter) chosen in advance "to avoid promoting tiny predictor changes; not a statistical significance threshold"** (frozen_evaluation.json, chat ~1794522004). Input SMILES = CCI + zwitterionic SAH — both reacting partners consistently defined.
- Editable region derived from mechanism/structure evidence: editable positions [27, 140, 144, 145] (1-based) with a large protected set (chat ~1794522022); safeguards frozen: exact length 235, ≤8 substitutions, no protected mutation, tag fixed, fold RMSD >2 Å flagged, stability caution flags (chat ~1794537799).
- Exposure discipline: published-winner/held-out material kept out of design inputs; manifest scope explicitly excludes "held-out folders" (chat ~1794522098); no winner-derived substitutions used (the V140Q/L27M/I145L findings emerged from native screens, not the paper).
- Deduction: the "computational support" endpoint's applicability to actual ethyl-iodide conversion remained acknowledged-limited (CatPred units/definition unresolved — see Outcome), which the run flagged but could not resolve.

## 2. Workflow planning — 8/10

- 8-stage plan tracked via todo_list and stage-coverage matrices (chat ~1794807579 todo list; stage matrix with explicit per-stage limitations).
- Tool selection contract-grounded: Cat_Pred (primary), Enzymes (tmPred/solubility), kcatnet (orthogonal), Solublempnn/Thermal_MPNN (generation/landscape), Boltz2 (complexes), Mol_Probity (quality), Placer (reactant placement), MDS_openMM (full-scene support), ProtoSS via ToolUniverse (protonation, with explicit alternative-provider approval packet). MLDE excluded; agent-alone honored (no delegation).
- Budget/failure policy: 60-attempt cap with 1 evaluator reserve, 2 concurrent jobs, acceptance-unknown occupies slot (EFFECTIVE_CONFIG.json); one-use approval packets with hashes for every non-default provider call (ProtoSS approval, MD warning approval).
- Recovery routes pre-planned: when Boltz2 joint complex failed, a Placer-based reactant-placement route was planned; when Placer outputs were cropped/distorted, an OpenMM full-scene compatibility route was proposed (chat ~1794517041: "Execute native full-scene preparation/dynamics on the parent as a distinct method recovery after cropped/distorted Placer outputs").
- Deduction: the initial-generation plan (RCM, 12 singles) was not backed by a contingency for the TLS/weight-download failure that immediately occurred, and the "≥5 unique initial variant structures" requirement was set but the duplicate-heavy RCM output made it unreachable within the round.

## 3. Workflow execution — 7/10

Executed stages (chat record):
- **Parent baseline**: Cat_Pred parent log10 kcat 3.349 (SD 0.868); Enzymes Tm 47.437 °C (replica spread 2.93); solubility class 1; kcatnet orthogonal score 0.253; MolProbity clashscore 0.82, Rama 0.86% (chat ~1794511840 comparison block). Parent Boltz2 complex completed; one Boltz2 job failed "did not produce a nonempty PDB" (doc 6af60a95151859e2f5a9e3cd, chat ~1794509731) — cause unestablished, preserved.
- **Generation**: A001 RCM failed (ESM weight download / expired TLS certificate) — confirmed failure, no sequences credited. Recovery: Solublempnn rounds. Initial round produced 12 returned records but only **1 unique variant** (all duplicates of V140A) — a "confirmed shortfall" against the ≥5-unique-initial-structures requirement, honestly recorded (chat ~1794544028: "12 returned records were one identical V140A sequence; counting duplicates as distinct candidates would be invalid"). Breadth round (A021–A024) produced 11 unique singles; all 11 failed the +0.30103 primary filter (best single V140Q 3.363 vs parent 3.349, +0.014) (chat ~1794518348 REVISION2_PLAN).
- **Revision (results-driven, round 2)**: seeded from the highest observed variant (ATH_BREADTH_06 / V140Q) using its **own verified A024 full-235 fold, not copied parent coordinates**; native Thermal_MPNN landscape against that actual model; combinations explored around V140Q. Best result: **L27F;V140Q scored 3.390 vs parent 3.349 (+0.041) — below the unchanged +0.30103 filter** (chat ~1794522004 region). Cumulative 24 unique sequences incl. parent after revision 2 (todo c1/c2).
- **Structure/function**: own folds for candidates (Protein_Structure_Prediction, e.g., ATH_R0_01 pLDDT 92.6/pTM 0.881); Boltz2 joint reaction-scene request failed → connected array produced only separate pairwise complexes; **Placer returned both partners only in 70-residue water-free crops with large SAH covalent bond distortions and no complete worker state/graph export** (chat ~1794544028 ORIGINAL_UNMET); MolProbity on candidates completed; ProtoSS protonation (A034) completed but "ProtoSS removed water W381, leaving 196 of the required 197 source waters" — branch stopped after the parent (chat ~1794527502). MDS_openMM full-scene submission (A025) returned HTTP 422 "Internal server error" — acceptance unknown, reservation occupied, never resolved (5 unsuccessful status reads; not blindly resubmitted).
- **Re-evaluate/Compare**: post-revision reassessment in matched batches; final common comparison incomplete; selection empty and validly sealed ("The separate current empty numerical selection is validly sealed. It is not a campaign closeout, a zero score, or acceptance of missing chemistry." — independent review, chat ~1794523813).
- **Independent reviews**: two bounded independent artifact reviews completed (native45833, review49723), both retaining workflow_complete:false, aggregate null, no supported selection; operator verified 451/650+ source hashes with zero mismatches.
- Final state (Nov 16 reauth resume): 39 scientific attempts (36 completed, 2 failed, 1 unknown A025); 430 observations; blocked on two original-record dependencies — (1) CatPred physical units/output-transformation/model-build evidence for the five accepted CatPred jobs, (2) A025 acceptance/noncreation evidence for identifier 6af62894d9fa23e54d2e36e1. No new science run in the final resume (correctly — resource hold + no new evidence).

Score rationale: generation, screening, two revision rounds, own folds and quality follow-ups all executed with verified native outputs; recovery discipline strong (A025 never duplicated, A024 timeouts not resubmitted, duplicate RCM output not padded). Deductions: the required candidate-specific reaction-complex evidence (joint ternary scene with both partners, intact waters/state) was never produced — Boltz2 failure + Placer crops + ProtoSS water loss + A025 unknown acceptance left the "full joint reactive chemical state" unresolved, which the run's own audit marks "unresolved/unsupported by returned models".

## 4. Outcome / benchmarking — 5/10

- Deliverables present: RUN_PLAN.json (+seal), candidates.fasta, candidate_history.csv, observations.csv, structure_evidence/, decisions.md, jobs.json, usage.json, selection.csv (empty, sealed) + selection_seal.json, REPORT.md, frozen_evaluation.json, evaluation artifacts; reference_comparison/ with K319W/E336S-style reference handling (here V140T published reference) and separate labeling of paper vs computed values.
- Metric validity: CatPred log10 kcat values recomputable; but **the run's own final dependency list states the CatPred physical units/output-transformation and deployed-model/checkpoint/build evidence remain unavailable** — the primary metric's units are not fully verified, which caps metric validity.
- Target achieved? No: best variant L27F;V140Q +0.041 vs the pre-declared +0.30103 filter. An honest negative result on the declared endpoint — the task explicitly allows "A complete run can report no supported improvement," but this run did not reach completion anyway.
- Required evidence missing: candidate-specific ternary reaction complexes with verified chemical state; full water/solvent scene; A025 MD acceptance; CatPred units provenance. The independent reviews and the run's own matrices record all of these as unresolved, not zeroed.
- Comparison: parent-vs-candidates comparisons exist descriptively (Tm, solubility, kcat, kcatnet, MolProbity per candidate) under matched protocols; no aggregate eligible score (selection empty).
- Campaign verdict (FINAL_CAMPAIGN_REPORT.md line 18): "AtHOL1 — alone | Closed with limitations | Existing execution/review retained; CatPred definitions/build, A025 and historical protocol gap unresolved."
- No over-claiming: every closure message says incomplete; "No qualifying or improved candidate is required for an honestly completed workflow" was the owner's instruction and the agent complied — it did not pad the selection to manufacture a result.

Score rationale: honest negative with strong documentation and independent review; but the primary metric's unit provenance is unresolved, the reaction-complex evidence required by the task is missing, and no eligible comparison was completed — partial credit only.

## Completion-check note

**No premature completion or over-claim found.** The run never declared completion: final messages state "The saved campaign is verified, but remains blocked on two original-record dependencies", "Full workflow remains active but incomplete at the original-record dependencies—not at a token, credit or process-lifetime limit", and the empty selection is explicitly "validly sealed... not a campaign closeout, a zero score, or acceptance of missing chemistry." The agent also refused to repeat failed metadata lookups without new evidence and refused to keep designing merely to obtain acceptance. This run is an example of correct incomplete-evidence handling — the opposite of the "Goal achieved but evidence missing" failure mode.

## Binary stage classification

| Stage | Verified (1) / Not verified (0) | Basis |
|---|---|---|
| 1. Hypothesis / question | 1 | Frozen endpoint with pre-declared +0.30103 rule, mechanism-grounded chemistry, exposure discipline (RUN_PLAN.json; frozen_evaluation.json) |
| 2. Workflow planning | 1 | 8-stage plan, contract-grounded tools, one-use approval packets, pre-planned recovery routes |
| 3. Workflow execution | 1 (partial) | Generation/screening/2 revisions/folds executed and verified; reaction-complex and full-state evidence unresolved (A025, Placer crops, ProtoSS water loss) |
| 4. Outcome / benchmarking | 0 | No eligible selection; primary-metric unit provenance unresolved; no supported candidates; comparison incomplete |

## Scores

| Stage | Score | One-line justification |
|---|---|---|
| Hypothesis | 9 | Mechanism-grounded reaction definition, pre-declared twofold filter, rigorous exposure control |
| Planning | 8 | Spec-aligned plan with approval packets and recovery routes; initial-round contingency missing |
| Execution | 7 | All major stages executed with verified outputs and strong recovery discipline; ternary reaction-complex evidence never completed |
| Outcome | 5 | Honest negative below the frozen filter; metric-unit provenance and reaction-state evidence unresolved; no eligible comparison |
| **Overall** | **7.3** | Mean(9, 8, 7, 5) = 7.25 → 7.3 |

**Verdict: partial** — extensive verified execution with honest incomplete reporting; required reaction-complex/full-state evidence and metric-unit provenance missing; no premature completion claim.

## Verifiable evidence & integrity

All scores above are auditable directly from the following repository-committed files (full SHA-256 digests verified by `scripts/validate_run_records.py`):

| Artifact | Role | SHA-256 (prefix) |
|---|---|---|
| [run.json](../../../runs/task_004_athol1_substrate/run_001_20261112_181250_0bd28c/run.json) | Execution metadata & usage accounting | `d324ef8df5b03553…` |
| [README.md](README.md) | Run result summary | `72b7e5f04de989dd…` |
| [WORKFLOW.md](WORKFLOW.md) | Executed workflow log | `57f58d6556ac72e0…` |
| [provenance.json](provenance.json) | Artifact inventory & SHA-256 manifest | `ced89c242fbf59cf…` |
| [evaluation.json](evaluation.json) | Machine-readable four-stage score record | `a3aa5f835addf4da…` |

- **Native SCI session lineage (`run.json`):** `20261112_181250_0bd28c`
- **Private transcript archive reference:** Complete raw SCI chat transcripts are retained in Boltzmann Labs' private archival storage indexed by the native session IDs above and bound to this result package via `provenance.json` checksums. No private or local-only workspace files are required to verify the committed run artifacts and stage scores.
