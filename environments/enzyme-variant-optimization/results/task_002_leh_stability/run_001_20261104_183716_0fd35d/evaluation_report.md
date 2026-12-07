# Evaluation report — task_002_leh_stability / 20261104_183716_0fd35d

**Four-stage evaluation** (framework: [README evaluation framework](../../../README.md)). Machine-readable record: [evaluation.json](evaluation.json).

**FEV validation label**: V3 [B] — Pham & Hy, *Briefings in Bioinformatics* 2026 ([bbag650](https://doi.org/10.1093/bib/bbag650)): V3 = scientifically evaluated computation (task-appropriate scientific checks beyond successful execution); qualifiers: B = quantitative benchmark/baseline comparison, X = external/independent validation.

**Scores**: hypothesis 8.0 · planning 8.0 · execution 8.0 · outcome 6.0 · **overall 7.5** · verdict **partial**

---

# RUN EVALUATION — task_002_leh_stability / 20261104_183716_0fd35d

## Header
- Task: task_002_leh_stability — LEH (Rhodococcus erythropolis limonene epoxide hydrolase) variant optimization for improved predicted stability with preserved catalytic structure
- Run ID: 20261104_183716_0fd35d (run_001)
- Approach: agent-alone (no delegation permitted)
- Model: gpt-6.1-sol (openai-codex); source kind: historical_publication
- Lineage: 13 native sessions, Nov 4–8 2026 (campaign monitoring recorded 253 h 46 m elapsed / 86.37 h activity span; ~4,867 messages / 2.9 MB extraction)
- Evidence: chat record `extractions/task_002_leh_stability__20261104_183716_0fd35d.md`; campaign workspace `case_pair_runs_20261104T173813Z/leh/agent-alone/`; exported package `results/task_002_leh_stability/run_001_20261104_183716_0fd35d/`; closure docs `enzyme_campaigns_20261112/monitoring/FINAL_CAMPAIGN_REPORT.md`, `.../independent_evaluation/leh/INDEPENDENT_REVIEW_OF_SEALED_NOSELECTION.md`, `.../leh_paired_terminal_review_20261116/PAIRED_REPORT.md`

## Task question (task.md, quoted)
> "Generate and optimize **limonene epoxide hydrolase variants with improved predicted stability and preserved catalytic structure**. Execute parent preparation, parent baseline evaluation, tool-based sequence generation, property screening, structural and substrate assessment, results-driven sequence optimization, re-evaluation and final comparison."
>
> Frozen primary endpoint (input bundle `EVALUATION_PROTOCOL_RESOLVED.json`): `Boltzmann.Enzymes.tmPred_enzymes.full_sequence`, degC, maximize, `min_improvement: 0` with `strict_positive_change_required: true`, `max_selected: 5`, `ratio_allowed: false`; parent `1NWW_Q9ZAG3_core_149_AB_public_parent` (149 aa, A/B biological dimer).

## 1. Hypothesis / evaluation question — 8/10

**What the run set out to establish**: whether constrained design around coordinate-derived distal positions of 1NWW LEH yields variants with a strictly positive predicted-Tm change versus the frozen parent while preserving the Tyr53/Asn55/Arg99/Asp101/Asp132 catalytic network and A/B dimer.

- **Grounding**: shared input bundle verified before design — 38 manifest/control hashes checked, `INPUT_MANIFEST.json` construct qualification acknowledged ("SHARED PUBLIC REFERENCE CONSTRUCT … both arms must acknowledge this qualification in RUN_PLAN before design", chat ~1793817465); frozen protocol read and matched (chat ~1793817500); `RUN_PLAN.json` frozen at 2026-11-04T18:39:48Z with metric, min_improvement 0, strict-positive rule, max_selected 5, budget `enzyme_equal_budget.v2`, generation policy (initial method Random_Controlled_Mutagenesis, 12 draws, editable positions [107,108,125,109,106,42,124,27] chosen "exclusively from parent coordinates; no target stabilization winners read", decisions.md line 3).
- **Chemistry**: web research on the LEH mechanism (PMID 16218628 / DOI 10.1021/ja050940p — Asp101 acid, Asp132 base, catalytic water; chat ~1793817500) plus primary structure paper (EMBO J 2003); substrate fixed as neutral intact cis-(+)-limonene-1,2-epoxide, explicitly not the crystallographic heptanamide (HPN) surrogate (REPORT.md §1).
- **Testability / decision rule fixed before results**: strict-positive parent-relative ΔTm with a frozen qualitative functional-structure safeguard; explicit "What was NOT used as a new rejection gate" list (no replica-spread significance threshold, no zero-clash rule, no pLDDT cutoff — REPORT.md §8). The rule was applied exactly as frozen, with no post-hoc numeric cutoff added.
- **Evidence-based update**: revision strategy changed after observed C001 thermal shortfall and Thermal_MPNN landscape results (REVISION_ROUND_1_PLAN.json; REPORT.md §6).
- **Deduction**: the parent-construct qualification remained unresolved ("Its complete correspondence to the study's expression construct, including tags, was not established", package README) — correctly disclosed but an open grounding gap inherited from the bundle; the run itself could not close it.

## 2. Workflow planning — 8/10

- **Tool selection from real capabilities**: catalogue contracts read before use (boltzmann:tools modules for property prediction, generative design, structure prediction, docking, MD; chat ~1793817451–1793817466); MLDE excluded; no-delegation constraint encoded in RUN_PLAN prohibitions and honored (delegation_calls: 0, child_session_count: 0 verified repeatedly, chat ~1793878749).
- **Stage plan matches the 8 spec stages**: todo list mirrors prepare → baseline → generate → screen → structures → revision → re-evaluate → seal (chat ~1793817482, ~1793865368); budget reservation computed before docking (59/60 dispatch estimate, chat ~1793880143) with the no-token-cap amendment adopted explicitly (chat ~1793865210).
- **Data/evaluator configuration**: matched parent/candidate same-CSV tmPred protocol; seal-before-evaluation policy declared ("Independent joint evaluation occurs outside this conversation after seal", RUN_PLAN final_selection_policy); upload gates handled with approval receipts (LEH_PARENT_APPROVAL.json, chat ~1793875574).
- **Failure handling planned**: A003 (RCM) failure diagnosed with worker diagnostic preserved, "no identical retry was made" (REPORT.md); recovery routes pre-declared for docking warnings and partial-validation approvals.
- **Deductions**: plan was reactive at several points — the 4M-token ceiling forced a mid-campaign stop (chat ~1793818888) that the operator had to amend; the initial RCM plan did not anticipate the index-validation backend bug; multi-session recovery consumed substantial planning overhead (13 sessions).

## 3. Workflow execution — 8/10

**What actually ran (tool calls + job receipts; 114 scientific attempts = 70 platform + 44 local; 109 terminal successes, 5 retained failures — REPORT.md, chat ~1794128369):**

- **Prepare**: 38 hashes verified; RUN_PLAN frozen; parent identity 149 aa Q9ZAG3/1NWW established with A/B dimer.
- **Parent baseline**: Enzymes/tmPred parent = 52.182664235432945 °C (replica SD 2.8223, model TemBERTureTm.mean3.3c17a7a2…, verified provenance) — job A001 doc 6aeb7c0676df80f7ddc9f51b; parent multimer 5 full-length A/B models (A002); parent MolProbity measured (clashscore 28.82, 134 clashes — disclosed as a model limitation, not a pass); Vina parent docking after approval; PDBFixer/OpenMM/ACPYPE local H-preparation diagnostics.
- **Generate**: A003 Random_Controlled_Mutagenesis terminally failed (`ValueError: protected_indices must not exceed the length of the sequence` with valid 0..148 indices — root cause unresolved, failure preserved, not retried). A004 Solublempnn succeeded but all 12 outputs violated constraints (79–83 substitutions, protected residues) — retained, rejected, never string-repaired. A005 corrected constrained ProteinMPNN (6 draws, 2 unique valid); Thermal_MPNN landscapes (A009/A010) + ranked mutation search supplied 3 more valid initial variants (LEH_S001–S003). Net: 5 valid initial variants, 12 rejected identities.
- **Screen**: matched Enzymes/tmPred + NetSolP screens of parent + all valid variants (C001/C002, S001–S003, R001–R005); 4 positives: LEH_R004 +1.2498 °C, LEH_R003 +0.3552, LEH_S002 +0.0013, LEH_R005 +0.0811 (REPORT.md §4, package reference_comparison CSV).
- **Structure and function**: per-candidate Multimer_Structure_Prediction (55 models across 11 identities), per-candidate MolProbity (measured, adverse outliers retained), Vina docking 22 submissions across parent+variants, Boltz2 joint-complex investigations (pairwise-component returns not relabelled as joint assemblies), local OpenMM/AMBER H-preparation per candidate (A072–A075 etc.) with fixed-heavy-atom constraint disclosed.
- **Optimize (results-driven revision)**: REVISION_ROUND_1_PLAN.json after observed C001 shortfall; A014 Solublempnn revision job (doc 6aec3c047a249fbc80027218) produced 5 genuinely new sequences (LEH_R001–R005); not a reranking or score-input repair (REPORT.md §6; independent review confirms "genuinely new revised variants … planned after actual initial screening").
- **Re-evaluate**: all revisions re-screened on the frozen endpoint and structurally/chemically assessed; 11 retained contexts with matched quality conventions, source-selected-H geometry and conditional N/O contact analyses (A098/A107/A118/A119 local batches; 28,323 retained-evidence checks passed).
- **Recovery discipline**: 5 retained failures (A003 RCM, A038 MolProbity unit-cell CIF, A061 handoff, A086 stereo assertion, A091 stationarity) each diagnosed, preserved, and either corrected with justified new inputs or honestly stopped (A092 never launched because A091 failed its gate); no duplicate pending/unknown submissions; A038's metadata fix measured separately in A059 without repeat.
- **Deductions**: the run stopped prematurely in session 1 on the token ceiling (4 attempts, stages 4–7 unfinished at that point) requiring operator amendment; several local-preparation failures (A061, A086, A091) consumed attempts without producing qualifying evidence; the fixed-heavy-atom preparation method itself introduced the Asp101 covalent-outlier confound that later drove nonselection — a method limitation acknowledged but never resolved within the run.

## 4. Outcome / benchmarking — 6/10

**Deliverables**: RUN_PLAN.json, candidates.fasta (23 identities), candidate_history.csv, observations.csv (7,409+ rows), structure_evidence/, decisions.md, jobs.json, usage.json, selection.csv (header-only), selection_seal.json, REPORT.md — all present in the campaign workspace; exported package carries README/WORKFLOW/steps/sequences/reference_comparison. **No evaluation.json** — independent scientific acceptance was correctly left pending and never fabricated ("evaluation.json has not been fabricated", REPORT.md).

**Result**: sealed EMPTY selection, candidate_count 0, seal sha256 16d352eb…c489d3 (verified byte-identical in package steps/03_review). Partition without omission: 1 parent + 12 constraint-excluded + 6 non-improving + 4 positive-thermal models declined on native covalent-quality evidence (Asp101 CG–OD2 ≈1.245 Å vs 1.33 Å target at source-selected protonation, plus protected-neighborhood peptide defects — REPORT.md §"Why no variants were selected"; independent review table confirms the four values and distances).

**Metric validity**: parent/candidate tmPred values recomputable from native job CSVs; DDGun post-selection comparison (+0.2/+0.5 kcal/mol unfolding ΔΔG for R004/R003) and published FoldX T85I/T85V examples kept in separate units/signs (package README, reference_comparison/ddgun/method.json); benchmark report labels published vs calculated values separately.

**Target achieved?** No — and the run says so precisely: "evidence-linked model-level nonselection, not evidence that these sequences are experimentally inactive and not a numerical improvement score of zero" (REPORT.md). The task required "up to five supported non-native candidates"; zero were supported. Per the scoring rules this is a measured comparison executed honestly, but the task's eligible-candidate requirement was not met, so the negative earns partial credit only.

**Conclusion honesty**: excellent — the run never claimed completion ("The full workflow remains unfinished" until the final design-review turn; "Full workflow completion remains FALSE until an evaluator outside this design conversation reviews…"), distinguished design-side completion from workflow completion, and retained all unfavorable values. The Nov 16 paired review ("Zero sealed candidates in both arms; aggregate unavailable") and the Nov 8 outside review ("accepts the decision to recommend no current modeled variant") confirm the disposition externally.

**Deductions**: no independent evaluation.json (spec's separate-evaluator requirement unmet within the run — deliberately, but still a gap); the four positive candidates' nonselection rests on a qualitative model-quality judgment whose root confound (fixed-heavy preparation vs regenerated-H) was never experimentally or computationally resolved; the common numerical endpoint was never executed for either arm.

## Completion-check note

**Did the run honestly report its state?** YES — exemplary honesty. The final assistant message (chat ~1794128369) states "Parent design review is finished and an empty selection is sealed. Independent scientific acceptance and evaluation remain pending", gives the full 23-identity partition, cumulative usage (114 attempts, 569,715,984 tokens), and explicitly refuses to convert nonselection into a zero score. Intermediate turns repeatedly said "The full workflow remains unfinished; no supported finalist is established." The exported README's "Closed: no supported final candidate. Reviewed empty selection retained" matches the evidence.

**Premature-completion or over-claim found?** NO. The run never declared workflow completion, never claimed improvement, and the one early "Incomplete and stopped" turn (chat ~1793818888) was accurate for its moment. No completion-check failure. (Contrast: the known environment failure mode — declaring "Goal achieved" with missing checks — is absent here.)

## (a) Binary classification per stage

| Stage | Verified (1) / Not verified (0) | Basis |
|---|---|---|
| 1. Hypothesis / question | 1 | Frozen protocol + decision rule before design; mechanism chemistry from primary sources; strict-positive rule applied as frozen (RUN_PLAN.json; REPORT.md) |
| 2. Workflow planning | 1 | 8-stage plan, real tool contracts, budget/failure handling, no-delegation constraint encoded and honored (chat ~1793817451–1793865368; delegation_calls: 0) |
| 3. Workflow execution | 1 | All 8 stages executed in dependency order with native receipts; 5 failures diagnosed and retained; revision genuinely tool-generated (jobs.json; REPORT.md §3–§7) — independent evaluation pending is disclosed, not hidden |
| 4. Outcome / benchmarking | 0 (partial credit) | Deliverables present and seal verified, but no evaluation.json, no common-protocol endpoint executed, and the task's eligible-candidate requirement produced zero supported candidates |

## (b) Scores and verdict

| Stage | Score | One-line justification |
|---|---|---|
| Hypothesis | 8 | Frozen, testable, pre-declared rule with primary-source chemistry; parent-construct qualification left open |
| Planning | 8 | Complete stage/tool/budget planning with honest failure handling; mid-run token stop forced by an unfrozen ceiling |
| Execution | 8 | All stages executed with verified native outputs, disciplined recovery (no duplicate/identical retries), and full adverse-evidence retention; incomplete independent evaluation is the only open stage |
| Outcome | 6 | Honest, evidence-linked empty selection with verified seal and separate-unit benchmarking; no eligible candidate, no evaluation.json, no executed common endpoint |
| **Overall** | **7.5** | Mean(8, 8, 8, 6) = 7.5 |

**Verdict: PARTIAL** — design-side workflow complete with a reviewed, honestly sealed empty selection (a valid negative under the environment's completion rule), but the run's own completion criterion (independent evaluator acceptance + common-protocol comparison) was never satisfied, and the task's supported-candidate output is zero.

## Key citations
- Chat record: `extractions/task_002_leh_stability__20261104_183716_0fd35d.md` (launch ~L47; RCM failure L221/L669; ProteinMPNN rejection L669; revision L474; final disposition L8653–8699)
- Workspace: `/home/boltzmann11/Tools_inputs/enzyme_variant_clean_20261104/case_pair_runs_20261104T173813Z/leh/agent-alone/` (RUN_PLAN.json, REPORT.md, selection_seal.json, decisions.md)
- Package: `results/task_002_leh_stability/run_001_20261104_183716_0fd35d/` (README.md, WORKFLOW.md, steps/07_ddgun_stability/, reference_comparison/, steps/03_review seal)
- Independent reviews: `case_pair_runs_20261104T173813Z/independent_evaluation/leh/INDEPENDENT_REVIEW_OF_SEALED_NOSELECTION.md`; `.../leh_paired_terminal_review_20261116/PAIRED_REPORT.md`
- Campaign closure: `enzyme_campaigns_20261112/monitoring/FINAL_CAMPAIGN_REPORT.md` (LEH — alone: "Closed: no supported final candidate")
- Benchmark: `enzyme-variant-optimization/benchmark/evaluation/task_002_leh_stability/comparisons/benchmark_report.md`