# Portfolio Review — task_004_lcat_reference_fab_cdrh3_reconstruction (Phase 1, independent audit)

**Reviewer:** antibody-evidence-reviewer (leaf worker, independent of portfolio author)
**Date:** 2026-11-19 (UTC)
**Subject:** `research/workflow_portfolio.json` (sha256 `5135597e1a2bb662699aea3b62050bd58d53eec7e19041dc0cdc544eacfbb99c`), audited against `target_dossier.md` (`f4880eac…c51`), `tool_capability_scan.md` (`13757115…394`), frozen task spec (`bc41fada…800b`) and benchmark reference (`7c8fc8f4…403`). All five hashes re-computed this session and matched the recorded effects — artifact identity confirmed.
**Method:** static read of all four inputs + independent local consistency checks (permitted: hash/path/env existence, no GPU probes, no execution, no submissions). Programmatic v3 field check: `/home/boltzmann10/.sci/cache/scratch/task004_review_fieldcheck.py` → `/home/boltzmann10/.sci/cache/scratch/task004_portfolio_fieldcheck.json` (0 structural problems).

---

## A. v3 structure review of workflow_portfolio.json — **OK**

Programmatic check (fieldcheck output) + manual read:

- Top-level: `request_id`, `phase`, `generated`, `inputs` (4 paths, all exist and hash-match), `provider_policy`, `workflows` (6), `ranking_status`="provisional_pending_independent_review", `open_questions` (9), `notes` (8 keys) — all present, none empty.
- Every workflow has `id`, `name`, `distinct_approach`, ordered `nodes`, `evaluation_plan`, `evidence`, `resource_estimate`, `risks`, `rank`, `rank_rationale`. Every node has `node_id`/`operation`/`tool`/`provider`/`inputs`/`outputs`. Ranks are a unique 1–6 permutation.
- All six `resource_estimate` values begin with "ESTIMATE" (labeled as estimates, with the documented-facts/estimate split carried from scan §2).
- Freeze-before-evaluate ordering verified programmatically: in all 6 workflows the evaluation node follows the freeze node.
- Citation spot-check (≥3 required; 8 performed, all resolve):
  1. `workflows[0].evidence[0]` → scan §1(c) AbFlow row (line 59): **independently confirmed** — repo `/home/boltzmann10/lcat_task004/AbFlow` exists; 5 checkpoints exist with sizes 0.66–10.16 MB (`checkpoints/paratope_centric_design.ckpt` = 10,162,713 B, matching "0.3–10 MB"); conda env `abflow_benchmark` exists; `run_5bv7_abflow/metrics_summary.json` exists and contains exactly the cited values (AAR H3 0.5263, CAAR H3 0.3333, RMSD(CA) aligned 1.1859, n=1, seed 2023 — lines 2–46).
  2. `workflows[0].evidence[2]` → benchmark reference.md lines 11–27: Table 1/2 aggregates and all five cautions present as claimed.
  3. `workflows[0].evidence[3]` → dossier §4–§6, §8 (lines 33–88): chain-mapping verification rule (line 39), exposure statement (§5), aggregate provenance + no-merge/caution discipline (§6), reporting discipline (§8) — all present.
  4. `workflows[1].evidence[0]` → scan §1(c) DiffAb row (line 63) + §4 item 4: dirs `/home/boltzmann10/platform_tools/diffab` and `models/diffab` exist; env `diffab` exists. (See finding E-2: checkpoints are in fact present — scan text is stale-conservative, not wrong.)
  5. `workflows[2].evidence[1]` → scan §1(c) AntiBMPNN row (line 61): weights dir `/home/boltzmann10/agent_sci_boltpro_errors_tools/antibmpnn/antibmpnn_model_weights` and `/home/boltzmann10/feb_work/ProteinMPNN/model_weights/abmpnn.pt` exist; envs `abmpnn_gpu`/`proteinmpnn` exist; script `/home/boltzmann10/finetuned_model/run_antibodympnn_on_backbones.py` exists.
  6. `workflows[5].evidence[0]` → scan §1(b): ToolUniverse SCI venv exists at the cited path.
  7. Scan's IgDesign-broken claim: `/home/boltzmann10/.sci/cache/scratch/tslp_igdesign` confirmed MISSING (pruned), env `igdesign` present but editable source gone — claim verified.
  8. Scan's PXDesign claim: `/home/boltzmann10/Dileep_kumar/PXDesign` MISSING, no `pxdesign` conda env — verified (open question 9 is accurate).

No missing or malformed v3 field. **OK.**

## B. Established / recent / benchmark / failure coverage per capability class — **OK**

Scan §3 table (lines 104–111) + portfolio jointly cover all four classes:

| Capability class | Established | Recent | Benchmark (CDR-H3/RAbD-tied) | Named failure mode |
|---|---|---|---|---|
| Antigen-conditioned CDR generation | DiffAb (2022) | AbFlow (2026), MEAN/dyMEAN noted | AbFlow Tables 1–2 (the task's own reference.md); H3-hardest marker (1.83 Å vs 0.63/0.55) | Training overlap on public 5BV7; RMSD §5.2-vs-App.C discrepancy; single-case ≠ aggregate |
| Inverse folding | ProteinMPNN (2022) | AntiBMPNN (2023), IgDesign (2025) | ProteinMPNN ~52–59% recovery; AntiBMPNN RAbD-style CDR gains; CDR-H3 ~30–40% class | Antigen-blind without pose; plausible-but-non-binding paratopes; recovery ≠ affinity |
| Structure completion | IgFold / AF2-class / ESMFold | Boltz2 (2025), Protenix | IgFold Fv benchmarks (sub-2 Å non-H3, H3 weaker) | pLDDT ≠ lDDT; re-predicted poses must not replace held-out native pose for DockQ |
| Evaluation | ANARCI (2016 lineage), DockQ (2016) | ANARCII 2.x, DockQ v2 usage | DockQ = the RAbD interface metric (Table 1) | Chain-mapping sensitivity; IMGT-vs-author numbering silently shifts CDR-H3 boundaries |

No gap. Coverage is explicit, per-class, and each cell names a tool or paper-anchored evidence. **OK.**

## C. Provider policy — **OK**

- `provider_policy` (JSON line 11) is verbatim the scan's recorded policy, including "an explicit open/other-provider consideration must survive into the ranked portfolio".
- Ranked portfolio composition: local open-source wf1 (AbFlow) and wf2 (DiffAb) hold ranks 1–2; mixed wf3/wf6; pure-Boltzmann wf4/wf5 at ranks 4–5. Non-Boltzmann lanes are ranked on readiness/evidence grounds stated in `rank_rationale` (wf1 line 80: benchmark method + fully present locally + prior executed run; wf2 line 157: independent family, ranked below wf1 "only on readiness") — not on provider tokens. Boltzmann appears as one option within grants (wf4_n3 notes restate "not a default"). `notes.provider_diversity_honored` accurately summarizes the span. **OK.**

## D. Evidence integrity — **OK, with 2 MINOR corrections**

Verified present:
- Aggregates carried as aggregates with cautions: wf1 `evaluation_plan` ("context labels only, never forecasts for this case"); `notes.aggregate_context_only` repeats Table 1, Table 2 and prior-run values under an explicit not-forecasts statement.
- No Table 1/Table 2 RMSD merging: explicit in dossier §6 caution 2, portfolio `aggregate_context_only` ("Table 1 and Table 2 RMSDs are never merged").
- RMSD-definition discrepancy flagged: wf1_n5 notes, wf1 risk 3, open question 3, dossier §6 caution 3.
- lDDT ≠ pLDDT: wf1_n5 notes, scan §3 (structure-prediction row).
- One-case ≠ 60-case mean: evaluation_plan + `aggregate_context_only` + dossier §6 caution 1.
- Reference exposure / training overlap: dossier §5; wf1 risk 1; `shared_discipline_nodes` item 4.
- L4F/N5D preservation and IMGT-vs-author numbering: embedded as first-node gates in all 6 workflows (`*_n1_input_verification_gate` outputs include "L4F/N5D preservation check") + wf1 risk 5 + open question 8 + dossier §2/§4.
- Freeze-before-evaluate: dedicated freeze node in all 6 workflows, hashed manifests, freeze record named as eligibility boundary (wf2_n5 notes).

MINOR findings (from my independent inspection of the prior run the portfolio cites):

- **D-1 (MINOR): prior-run characterization is incomplete — only 1 of its 3 populations is described.** `run_5bv7_abflow/metrics_summary.json` contains `one_shot` (n=1, seed 2023), `abflow_g30` (n=32, seed 20261114, "1-shot mean over pool"), and `multi_cdr_1shot` (n=1, declared separate track). Portfolio wf1_n2 and `notes.aggregate_context_only` cite only the n=1 one-shot numbers; scan §1(c) (line 59) and §4 item 7 likewise say "1-shot, seed 2023". The run directory additionally contains `gen_g30/` (32 candidate PDBs + `generation_freeze.json` with pose-blind pmets ranking frozen 2026-11-14 **before** native scoring — freeze discipline is documented in the prior run) and a `gen_g30_prev/` superseded pool that must not be blended. The wf1_n2 re-verification gate is the right control, but it should be pointed at ALL THREE populations (protocol, seed, freeze discipline, and gen_g30_prev exclusion), not just the one-shot.
- **D-2 (MINOR): definition qualifier dropped in one place.** wf1_n2 correctly says "RMSD(CA) aligned 1.1859", but `notes.aggregate_context_only` drops to "RMSD(CA) 1.1859". The prior run's own `metric_definitions` show why the qualifier is mandatory: whole-antibody Kabsch-aligned 1.19 Å vs CDR-H3 Kabsch-aligned 2.04 Å vs CDR-H3 in-place (Appendix-C/Table-1 class) 14.47 Å. An unqualified "RMSD(CA)" beside Table 1's 8.25 ± 4.55 Å invites exactly the definitional confusion the benchmark forbids.

## E. Scientific distinctness and rank defensibility — **OK** (rank order endorsed; 2 recorded observations)

Distinctness: wf1 joint flow-matching seq+struct (benchmark method, local); wf2 E(3)-equivariant diffusion (independent generative family, local); wf3 inverse-folding + IgFold completion + superposition re-embedding (decoupled hypothesis, two declared confounder adapters); wf4 platform-hosted regeneration (same operation class, different stewardship/contract); wf5 full-atom-design service of a different lineage behind a contract-confirmation gate; wf6 registry-discovery/evaluation-redundancy lane. No two share a generative core; the shared six-metric frozen evaluation stack is correct design (like-for-like comparability), not duplication.

Rank defensibility: 1–2 on demonstrated local readiness (wf1 additionally is the benchmark method with a prior executed run); 3 below 1–2 on adapter confounders + intrinsically lower method-class recovery; 4–5 platform lanes on unverified readiness + payload traps + epitope hypothesis; 6 included on the provider-diversity mandate with honest conditionality. The `discriminating_pilot` note correctly defers wf1-vs-wf2-vs-wf3 to a bounded matched Phase-2 pilot.

- **E-1 (observation, no rank change): DiffAb checkpoints ARE present.** Independent walk found `/home/boltzmann10/platform_tools/models/diffab/{fixbb.pt (58.1 MB), codesign_single.pt, codesign_multicdrs.pt, structure_pred.pt (61.4 MB each)}` (mirrored under `platform_tools/diffab/models/diffab/`). Scan §1(c)/§4 item 4 ("checkpoint presence not yet confirmed") and open question 2 are resolved on the checkpoint half; only torch-1.12.1/sm_86 compatibility remains open. This narrows the wf1–wf2 readiness gap but does not reorder: wf1 retains benchmark-method status + demonstrated prior execution.
- **E-2 (observation for Phase-2 pilot design):** the prior `abflow_g30` pool (n=32) collapsed to `unique_h3: 4` (`gen_g30/freeze_record.json`) — the Phase-2 pilot should carry a dedup-by-designed-CDR discipline so equal sample counts mean equal unique-sequence counts across lanes.

## F. Constraint compliance — **OK**

- `notes.phase_discipline`: no generation/evaluation/submission/upload/install/GPU-probe performed; every execution-adjacent step is a Phase-2 node behind gates. Consistent with the artifacts (research tree contains only `research/` + `research/sources`; nothing under `runs/` or `lcat_results/`).
- `notes.no_budget_statement`: explicitly sets no sampling budgets and states native 30-iteration/900-second defaults are NOT adopted as scientific budgets; budget selection deferred to Phase 2. No candidate counts, iteration counts or time limits found in any node (wf4_n3: "declared candidate count (Phase-2 decision; no budget set now)").
- Masked-input bytes correctly declared unseen: dossier §4 ("Actual masked-input bytes have NOT been seen in this phase"; no mask residue list asserted), open question 1, and every workflow's n1 receipt gate treats the input as a later-phase artifact to be hashed on arrival.
- The portfolio contains no execution authorization language; submission-discipline notes describe Phase-2 behavior only.

---

## Consolidated corrections (ranked by severity)

No MAJOR findings. All corrections are MINOR, evidence-description-level; none changes structure, gates, or ordering:

1. **MINOR (D-1):** Correct the prior-run characterization in the portfolio (wf1_n2 notes, `notes.aggregate_context_only`) and scan to enumerate all three populations of `run_5bv7_abflow/metrics_summary.json` — `one_shot` n=1 seed 2023, `abflow_g30` n=32 seed 20261114 (pose-blind pmets freeze documented in `gen_g30/generation_freeze.json`), `multi_cdr_1shot` n=1 (declared separate track) — and make the wf1_n2 gate re-verify all three plus the exclusion of the superseded `gen_g30_prev/` pool.
2. **MINOR (D-2):** Restore the "aligned" qualifier on the prior-run RMSD wherever quoted (`notes.aggregate_context_only`), or better, quote it as "RMSD(CA) whole-antibody Kabsch-aligned 1.1859 Å (CDR-H3 in-place 14.472 Å / CDR-H3 aligned 2.0418 Å per the run's metric_definitions)".
3. **MINOR (E-1):** Update scan §1(c)/§4 item 4 and open question 2 to record that DiffAb checkpoints are present at `platform_tools/models/diffab/` (4 files, 58–61 MB, verified this review); torch/sm_86 compatibility remains the only open wf2 readiness item.

## Verdict

**The provisional ranking MAY BE FINALIZED, WITH THE THREE MINOR CORRECTIONS ABOVE** (all are evidence-description fixes; none alters workflows, gates, ranks, or the Phase-2 boundary). No rework required.

**Reviewer independent rank order: unchanged from the draft** — wf1_abflow_local_paratope_centric, wf2_diffab_local_diffusion, wf3_antibmpnn_inverse_folding_plus_completion, wf4_agcdr_diff_platform_regeneration, wf5_igdesign_platform_service, wf6_tooluniverse_alternative_provider — with the note (E-1) that wf2's readiness evidence is stronger than the draft states.

*Scope note: this review establishes artifact/source consistency and citation traceability, not biological truth or execution readiness; per assignment, readiness gates remain Phase-2 controls. Reviewer performed no generation, submission, or provider switch.*
