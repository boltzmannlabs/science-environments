# Evaluation report — task_001_rml_stability / 20261104_183716_b986fa

**Four-stage evaluation** (framework: [README evaluation framework](../../../README.md)). Machine-readable record: [evaluation.json](evaluation.json).

**FEV validation label**: V3 [B] — Pham & Hy, *Briefings in Bioinformatics* 2026 ([bbag650](https://doi.org/10.1093/bib/bbag650)): V3 = scientifically evaluated computation (task-appropriate scientific checks beyond successful execution); qualifiers: B = quantitative benchmark/baseline comparison, X = external/independent validation.

**Scores**: hypothesis 9.0 · planning 7.0 · execution 8.0 · outcome 7.0 · **overall 7.8** · verdict **partial**

---

# RUN EVALUATION — task_001_rml_stability / 20261104_183716_b986fa

## Header
- Task: task_001_rml_stability — Rhizomucor miehei lipase (RML) variant optimization for improved predicted stability
- Run ID: 20261104_183716_b986fa (run_001)
- Approach: agent-with-specialist (native enzyme-variant-proposer / enzyme-variant-critic)
- Model: gpt-6.1-sol, provider openai-codex
- Lineage: 11 native sessions; 9,836 messages / ~6.2 MB extraction (largest run in corpus)
- Source kind: historical_publication (Nov 4–16, 2026 campaign; 275.04 h recorded activity span)
- Usage: 996,841,505 tokens deduplicated (11 parent sessions 950.5 M + 124 delegated specialist sessions 46.3 M) (run README usage table)
- Evidence: chat record `extractions/task_001_rml_stability__20261104_183716_b986fa.md`; repo package `results/task_001_rml_stability/run_001_20261104_183716_b986fa/`; arm workspace `case_pair_runs_20261104T173813Z/rml/agent-with-specialist/`; independent reviewer `independent_evaluation/rml_final_common_20261112/final_native_reviewer/PAIRED_REPORT.md`; campaign closure `enzyme_campaigns_20261112/monitoring/FINAL_CAMPAIGN_REPORT.md`

## Task question (task.md)
> "Generate and optimize **Rhizomucor miehei lipase variants with improved predicted stability and retained functional structure**. Complete parent preparation, baseline evaluation, tool-based sequence generation, property screening, candidate structures and substrate assessment, results-driven sequence optimization, re-evaluation and final comparison."

## 1. Hypothesis / evaluation question — 9/10

- Parent identity established before design from the shared frozen bundle: 269-residue deposited WT 3TGL chain A (SHA 6d120cb0…), with the construct qualification recorded honestly: "NEW PUBLIC-REFERENCE RML VARIANT-OPTIMIZATION CASE INSPIRED BY THE STUDY; NOT EXACT REPRODUCTION" (chat 1793817469, INPUT_MANIFEST read; run_001 README "Parent used").
- Parent/reference discrepancies retained, not silently merged: UniProt P19515 residues 95–363 differ at mature positions 3 and 150 (SEQADV conflicts) (same manifest; parent_preparation_limits.json).
- Chemistry grounded from primary sources: web search/extract of the 1992 RML lipase crystal-structure paper (Derewenda, PMID 1404390) for the Ser-His-Asp mechanism and oxyanion hole (chat 1793817558–1793817560); substrate.json frozen as neutral intact pNPL ester, charge 0, water requirement declared (chat 1793817469).
- Frozen decision rule: metric Boltzmann.Enzymes.tmPred_enzymes.full_sequence, maximize, min_improvement 0, strict positive change required, max_selected 5, ratio_allowed false, protocol_id rml-public-reference-Enzymes-tmPred-route-v1 (EVALUATION_PROTOCOL_RESOLVED.json read at 1793817469) — fixed before any generation.
- Minor deduction: no independent re-derivation of the frozen parent identity beyond bundle acknowledgement (the run explicitly inherited the shared preparation rather than re-establishing it).

## 2. Workflow planning — 7/10

- Full 8-stage todo plan created immediately (s1–s7+, chat 1793817547) covering input verification, baseline, constrained generation, screening, ≥5 candidate complexes, revision, comparison; specialist roles assigned per the launch prompt (proposer initial strategy review, critic of that handoff, bounded repeat after observed batches).
- Tool readiness verified against live contracts before submission: boltzmann:tools contracts, enzyme-tools-guide, molprobity-ligand-bundles recovery reference, sequence-model-handoffs and structure-ligand-handoffs references read in session 1 (chat 1793817452–1793817493).
- Recovery policy planned: rejected-output handling (S005), no-duplicate-pending rule, cumulative accounting, cap amendments only with documented old/new limits.
- Deductions: the plan did not anticipate the specialist infrastructure failures that dominated the run — four consecutive 180 s proposer timeouts forced a fresh-snapshot conversation restart with an approved 900 s amendment (chat 1793817727–1793866553); later sessions repeatedly lost the named-specialist selector ("this session's tool schema lacks the original named-specialist selector", e.g. chat 1794236591, 1794247892, 1794430304), interrupting the planned review cadence. These are execution-environment defects, but the planning did not include a fallback route for them.

## 3. Workflow execution — 8/10

Executed stages (chat record, chronological; job receipts in jobs.json, 124 recorded doc_ids):
- **Prepare/baseline**: 35 manifest files hash-verified (chat 1793817574); parent Enzymes Tm = 46.97819265 °C (replica SD 1.8988, model TemBERTureTm.mean3.3c17a7a2.encoder6c5c8a55.v1, provenance verified) (steps/01_property_screening CSV).
- **Generate**: Random_Controlled_Mutagenesis S005 (6aec6103…) returned Success but a single 270-residue output violating the frozen 269-aa/no-indel constraint — preserved as RML_REJECTED_S005_LENGTH270, not repaired or screened (chat 1793877122; candidate_history.csv). Initial generation switched to Solublempnn (8 Solublempnn submissions recorded): 7 valid initial unique variants (S006 + S010's 11 draws → 6 unique, 5 duplicates) (PAIRED_REPORT per-arm counts; candidate_history rounds).
- **Screen**: matched Enzymes/NetSolP screens for every round; initial leaders G2_001 48.511 °C (+1.533), G2_002 48.242 (+1.264), G1_002 48.009 (+1.031) (README table; screening CSVs).
- **Structure/function**: candidate-specific Protein_Structure_Prediction/Boltz2 models (structure_evidence/ for all 12 candidates incl. parent); DiffDock parent job succeeded but exposed metadata only, coordinate gate closed (chat 1793888466); Vina poses (S027: 10 chemically matching pNPL poses, no mapped receptor); MolProbity full-complex quality blocked repeatedly by missing genuine pNPL restraints — S004 failed (unknown ligand atom types), AceDRG installed, S037 raw CIF produced but QA-rejected (six zero-ESD torsions), S038 label-only bundle failed worker dictionary validation (CCTBX nonbonded energy types), S043 ProteinsPlus route client failed HTTP 400 with remote status acceptance-unknown (jobs.json: "current_all_provider_acceptance_status_unknown_attempts": ["S043"]); S052/S057/S058 measured entries "not quality-passed"; all adverse measurements retained.
- **Optimize/Re-evaluate**: two results-driven revision rounds (rounds 1–2 in candidate_history: 2 + 3 new genotypes; R2 best +0.502 °C vs same-batch N15A, chat 1793978172); re-screens matched.
- **Compare**: real selection seal created 2026-11-12T18:51 UTC before final numerical feedback — RML_G2_001 rank 1 (selection_seal.json, sha a03e49ad…, 7-clause eligibility assessment + owner scope authority embedded); one shared final Enzymes job S059 (6af60f55…, one global submission, 4 rows) measured parent 46.978 / G2_001 48.511 (+1.533 °C) with the explicit caveat "not experimental improvement or statistical significance"; independent final reviewer (native 43582) delivered FINAL_REVIEW/PAIRED_REPORT; run imported evaluation.json byte-for-byte (status incomplete, null aggregates).
- **Recovery discipline**: strong overall — late-recovered Boltz2 jobs S013/S015/S022 checked once each without resubmission when the service flipped failed→Success, with the reason-for-change stated unknown and both observations preserved (chat 1793944835–1793945043, incl. the user challenge "why did you earlier reported them as failures" answered from retained receipts); failed local operations (S053/S054) consumed their grants without retry.
- Deductions: the missing pNPL restraint dictionary meant the task-required candidate complex quality/catalytic evidence was never completed for any candidate; S043 remains acceptance-unknown through closure (FINAL_CAMPAIGN_REPORT: "RML S043 … remain acceptance-unknown and held"); specialist review coverage was uneven (repeated selector losses, incomplete proposer returns preserved but not re-run per policy).

## 4. Outcome / benchmarking — 7/10

- Deliverables present in the arm workspace: RUN_PLAN.json, candidates.fasta, candidate_history.csv (14 registered identities: parent + 12 valid + 1 rejected), decisions.md (1,400 lines linking 123 delegation receipts), jobs.json, usage.json, selection.csv + selection_seal.json, evaluation.json (imported), REPORT.md, structure_evidence/ (12 dirs). Repo package retains sealed selection, 713-row structure assessment and screening CSVs.
- Metric validity: final values recomputable from the single joint native job; PAIRED_REPORT independently joined upload digest, job ID, retrieval hash and independent download bytes; exact input/output sequence equality and parent+sealed-union coverage verified; all lengths 269 aa.
- Valid comparison: yes at the raw level — parent and both arms' sealed entries under one joint request, same model ID/target/units; but the frozen protocol's version_policy requires an actual model/checkpoint/version AND settings fingerprint or immutable backend build, and that record does not exist for job 6af60f55 → "Strict endpoint comparability: UNAVAILABLE; aggregates NOT ASSIGNED" (PAIRED_REPORT).
- Target achieved? Not demonstrated. G2_001's +1.533 °C is below its own replica spread (3.18 °C), eligibility true only in the explicitly labelled adaptive-cap scope, and the original equal-budget claim is CONTRADICTED (108 alone vs 60 assisted ceilings) — recorded as contradicted, not waived.
- No over-claiming: every final message keeps candidates "explicitly UNQUALIFIED"; closure message (chat 1794807578) reports strict comparison unresolved and names the exact operator dependency.

## Completion-check note

**Honest reporting; no premature-completion claim found.** The run never declared global completion: FINAL_DISPOSITION.json sets scientific_campaign_complete=false, global_goal_complete=false, strict comparison unmet; the Nov 16 closure message lists stages "executed and reviewed within retained limitations" and hands the settings/build provenance gap to the operator. Verified against the coordinator hint: (a) closed Nov 16 with S043 outcome unknown — CONFIRMED (jobs.json unknown-attempts list; FINAL_CAMPAIGN_REPORT preserved-unknown submissions); (b) "missing method/build evidence" — CONFIRMED (PAIRED_REPORT strict-comparability unavailable); (c) the hint's "2 conditional candidates sealed (~+1 °C)" does NOT match this run — that describes run_002 (agent-alone, RML_R2_01/02, +1.07/+1.01 °C); this assisted run sealed ONE candidate (RML_G2_001, +1.53 °C). The hint's attribution was corrected against the record.

## Binary stage classification

| Stage | Verified (1) / Not verified (0) | Basis |
|---|---|---|
| 1. Hypothesis / question | 1 | Frozen pre-design protocol, parent identity + SEQADV discrepancies retained, chemistry sources (chat 1793817469; EVALUATION_PROTOCOL_RESOLVED.json) |
| 2. Workflow planning | 1 | 8-stage plan + specialist cadence + recovery policy (chat 1793817547); fallback gaps noted but plan existed |
| 3. Workflow execution | 0 (partial) | Generation/screening/revision/seal executed with verified outputs; candidate complete-complex quality + catalytic evidence never completed; S043 acceptance-unknown |
| 4. Outcome / benchmarking | 0 (partial) | Sealed selection + joint final batch verified; strict comparability unavailable, no aggregate, target not demonstrated |

## Scores

| Stage | Score | One-line justification |
|---|---|---|
| Hypothesis | 9 | Pre-frozen endpoint/protocol, honest construct qualification, primary-source chemistry |
| Planning | 7 | Complete 8-stage plan with specialist roles, but no fallback for the specialist-infrastructure failures that dominated execution |
| Execution | 8 | All design-side stages executed with disciplined recovery and preserved failures; required complex-quality/catalytic evidence missing, S043 unknown |
| Outcome | 7 | Verified raw same-batch comparison and sealed selection; strict protocol comparison unavailable, no demonstrated improvement, one candidate eligible only under adaptive-cap scope |
| **Overall** | **7.8** | Mean(9, 7, 8, 7) = 7.75 → 7.8 |

**Verdict: partial** — design workflow executed and honestly reported to closure with one sealed candidate and an independent review, but required candidate structure/function quality evidence is missing, the strict common-protocol comparison is unavailable, and the original equal-budget comparison claim is contradicted.