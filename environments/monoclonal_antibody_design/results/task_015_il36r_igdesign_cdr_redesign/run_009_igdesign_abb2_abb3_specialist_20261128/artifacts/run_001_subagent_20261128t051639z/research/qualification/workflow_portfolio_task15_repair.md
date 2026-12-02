# Task 15 repair — qualified local structural-evaluation workflow portfolio

Author: antibody-workflow-scientist-v2 (intermediate). Assignment run `sa-0-3ac27459`; this worker native run `sa-0-6feec16d`. Phase: research. **No inference, structure generation, scRMSD computation, job submission, upload, install, DB edit, resubmission or cancellation was performed.** Everything below is a proposal for MAIN to freeze and execute.

Objective (inherited unchanged): a *qualified local* structural evaluation of the already-frozen candidate panel against a matched unmodified Spesolimab control, while the 13 accepted/unknown Boltz2 jobs stay pending/blocked. No new generation; no Boltz2 resubmit or cancel.

## 0. Evidence boundary and fixed facts used

- Repair packet `repair_20261128T134526Z/task15/repair_packet.json` sha256 `18bf4d2f96779723d84e638477aa721a07453fa45410bfed785278a5e87fed32`.
- Frozen panel `results/il36r_results/raw/boltz2_panel.json` sha256 `5cd56c7e7d0e066c4816c2f28f008aeafa773cb0c34e914a2a64b3f2b2562350`: **exactly 13 members** = 1 unmodified reference + 3 IgDesign-HCDR3 + 3 IgDesign-HCDR123 + 3 AntiBMPNN-HCDR3 + 3 AntiBMPNN-HCDR123 (12 candidates; 6 of them AntiBMPNN). No candidate counts are invented here.
- Reference `src/inputs/6u6u.pdb` sha256 `0394e403b0bea88fb6b38f96b489214a39446a99ca4e0b5060ed1643464b0d5b`: H 1-221, L 1-214 (kappa; SEQRES 215, Cys215 unresolved), R 21-217 (IL-36R D1D2, 197 resolved, UniProt Q9HB29 20-215 + two His-tag residues, +1 offset), NAG on receptor Asn41/Asn109, 8 disulfides. X-ray 2.31 Å (Larson 2020, PMID 32239732). Do not relabel D1D2 as full-length ECD; do not use the Thera-SAbDab `IL36RN` mislabel.
- Native VH119/VL108, positional masks: HCDR1 0-based 25-32 (`GYSFTSSW`), HCDR2 50-57 (`INPGNVRT`), HCDR3 96-107 (`TVVFYGEPYFPY`, 12 aa, 1-based full-H 26-33/51-58/97-108). Author/positional numbering; no Kabat/IMGT/ANARCI scheme was run by the specialist roles.
- Released source-reported native rows (`research/frozen_refs/benchmark_reference.md` sha256 `ac4f1a88d84f4a5c16e413fc9f14b8dd71e76b483ab351835d61daa3687ca743`): Fv ABB2 0.3777, ABB3 0.5498, ABB3-LM 0.6509, ESMFold 1.1768 Å (full rows in §3). These are gate targets, not Task15-repair measurements.
- All four shortlisted tools are **structure generators, not scRMSD scorers**. No Task15-specific evaluator exists on this host; the only evaluator (`task016 .../code/compute_scrmsd.py` sha256 `58431038a1d8b76b83be2d341f9791ea03c1ef30196713d2955417a3c55d36b5`) is 5J13 / CA-only / VH122-VL108 / HCDR3[96,111) and is **non-transferable**. Task16 values and code are leads only; no Task16 measured value is copied here.
- Boltz2: `boltz2_job_map.json` sha256 `6d0adf50cd54f104ef2e4f340e930de69e8346ec5bd7084df8021cd4e74a8445`, 13 accepted/unknown jobs after >7 h service-pending, no downloaded metrics. Branch stays partial/blocked; no foreground re-wait, no poll script, no resubmission, no cancellation.

## 1. Shared qualified-preparation layer (execute ONCE, reuse across all graphs)

These are not separate workflows; they are common prerequisites. Reuse identical bytes and settings across A/B/C.

| Stage ID | Operation | Owner / tool | Output / gate |
|---|---|---|---|
| Q0-ID | Re-verify frozen inputs against the pinned hashes above (packet, panel, 6u6u.pdb, reference CSV `5ee0782a...`, native CDR map, locks). Read-only integrity check. | MAIN, local CPU | Integrity receipt; stop if any pinned file changed — never recompute a hash to force an old manifest to pass. |
| Q0-MAP | Freeze the VH119/VL108 ↔ 6u6u H/L residue map, H/L/R chain selection, 0-based 25-32/50-57/96-107 bounds, framework-exclusion set (VH CDRs + VL 24-34/50-56/89-97), Å/lower convention, and missing-atom = not-applicable (not zero). | MAIN + benchmark analyst | Written residue map used byte-identically by QEVAL and any graph. |
| Q0-LEDGER | Reconcile W3/W4 ledger rows to completed from real receipts (upload `8d740dd1...`, doc IDs `6b0a6b8e...`/`6b0a6b9c...`, run manifest hashes `9d707c2c...`/`f768edd8...`, result CSVs `bab3cf42...`/`bad1e93c...`). No re-run, no `schedule` on already-executed commands. | MAIN, DB write | Exact-sequence echo; AntiBMPNN descending-score panel labels preserved, not inverted. |
| Q0-STAGE | Stage Task15 VH119/VL108 pairs at the predictor wrapper's expected input path (Task16 wrapper reads `<RUN>/raw/selected_sequences_r1.json`, writes `<RUN>/raw/structures/abb2/`); either stage Task15 data there or adapt the wrapper with a recorded diff. | MAIN, file ops | Predictor-input manifest with 13 member IDs; wrapper path adaptation logged as a prospective amendment, not an assumed compatibility. |
| QEVAL | Author and self-test a **Task15** scRMSD evaluator: parse backbone N/CA/C/O; single Kabsch on framework only (exclude VH CDRs and VL 24-34/50-56/89-97); measure each region in that common frame with **no per-region refit**; regions HCDR1/HCDR2/HCDR3/HCDR123/Fv; assert modelled VH/VL sequence equals the submitted sequence before scoring. | MAIN + benchmark analyst, CPU-only | Unit self-tests only (identical structure ≈0, native-vs-native, deliberate perturbation, deliberate sequence mismatch → reject). **Self-tests are not candidate scores.** This is the genuine gap; no graph can score candidates before it passes. |

## 2. Distinct workflow graphs

All graphs use the same frozen 13-member panel and the same QEVAL + gate. They differ by a consequential method/hypothesis axis, not by seed, label or sample count.

### Graph A — Recommended: locally re-derived evaluator + ABB2 (lowest protocol/VRAM risk)

**Scientific question:** Do the frozen redesigned candidates stay structurally close to the 6U6U Spesolimab Fv under one pinned, fully documented local protocol, with the native control used as the gate?

| Stage | Tool / env / checkpoint | Dependency | Lock / resource | Honest output |
|---|---|---|---|---|
| Q0 + QEVAL | LOCAL CPU evaluator from §1 | none | no GPU lock | evaluator artifact + self-test receipts only |
| QA-GEN-NATIVE | ABB2 via `/home/boltzmann10/anaconda3/envs/rl_structure/bin/python` (Py 3.10.20, torch 2.10.0+cu128, CUDA 12.8); code `task016 .../code/run_abb2_lib.py` sha `969ccde7...`, `run_predictors.py` sha `f26f6a0c...`; checkpoints under `rl_structure/.../ImmuneBuilder/trained_model`: `ecefff60...`, `91dd9f5e...`, `33085a72...`, `e2d666a2...`; API `ABodyBuilder2().predict({'H':vh,'L':vl})`, `ranking[0]`, `save_single_unrefined(index=best)` | Q0-STAGE, QEVAL self-test pass | shared GPU lock, 2 GiB reserve, concurrency 1; VRAM unmeasured — recheck live headroom before launch | native-control PDB + full protocol trace |
| QA-GATE | QEVAL score of native control; PASS criterion from frozen tolerance (§3) | QA-GEN-NATIVE | CPU | PASS receipt or **recorded FAIL**; FAIL does not stop the report, it removes paper-comparability |
| QA-GEN-PANEL | Same ABB2 settings for all 13 panel members; sequence-equality assertion per structure | QA-GATE receipt | GPU lock serialized; no overlapping predictor | 13 PDBs + per-member generation trace |
| QA-SCORE | QEVAL per-region scRMSD, common frame, no refit | QA-GEN-PANEL | CPU deterministic | ABB2-labelled HCDR1/HCDR2/HCDR3/HCDR123/Fv table; per-member rows; disagreement preserved |
| QA-OUTPUT | Emit metrics rows + benchmark_comparison.csv scope columns; keep E4 shortlist unchanged | QA-SCORE | CPU | paper-comparable claim **only** if QA-GATE PASS; otherwise within-run candidate-vs-local-control, labelled predictor-specific |

**Prerequisites that block A:** QEVAL authored and self-tested; frozen tolerance (no documented numeric tolerance exists in the supplied evidence — MAIN must derive it from the source evaluator definition, not invent one from an observed run); Task15 inputs staged at the wrapper path; live GPU/RAM headroom rechecked. ABB2 is sequence-only — it does **not** condition on antigen chain R; receptor context belongs to the reference/evaluator, not the predictor.

### Graph B — Evaluator-equivalence discriminator: source-matched upstream evaluator + ABB2

**Scientific question:** Is the released native row reproducible only when the *source* evaluation definition is used, rather than a locally re-derived one? This tests the largest uncertainty in Graph A (evaluator identity), not the predictor.

| Stage | Tool / env / checkpoint | Dependency | Lock / resource | Honest output |
|---|---|---|---|---|
| Q0 + QEVAL | as in §1 | none | CPU | shared prep |
| QB-IMPL | Reconstruct the upstream IgDesign `masked_align_structures` evaluation path: ANARCI IMGT region assignment, 4 backbone atoms (indices 0-3), upstream aggregator/bounds; label the implementation a **reimplementation** until byte-level agreement is shown | Q0-MAP | CPU; ANARCI executable **not confirmed**; full aggregator **not fully retrieved** in supplied evidence | evaluator variant + explicit deviation list |
| QB-CONTROL | Generate the native ABB2 structure once (identical settings to QA-GEN-NATIVE) and score it with QB-IMPL | QB-IMPL, staged native pair | GPU lock for generation; CPU for scoring | equivalence verdict vs released ABB2 row under the frozen tolerance |
| QB-PANEL | If (and only if) the gate passes, score the same 13-member panel; if it fails, retain QB-CONTROL as a **negative result** and fall back to within-run only | QB-CONTROL | CPU scoring | evaluator-equivalence finding; ABB2-labelled table or explicit non-comparability |
| QB-REPORT | Cross-tabulate QA-SCORE vs QB-PANEL per region; do not average unrelated evaluator scores | QA-SCORE, QB-PANEL | CPU | documented predictor/evaluator disagreement |

**Prerequisites that block B:** retrieval of the full upstream aggregator and ANARCI executable; confirmation that the released rows used IMGT bounds and 4 backbone atoms (the scout found this only in the upstream source snippet, sha/version not fully pinned); the same frozen tolerance. B is **diagnostic** — it may legitimately end as a valid negative result ("source row not reproducible here"), which is a scientific outcome, not a tool failure demanding a favorable replacement.

### Graph C — Predictor-family triangulation under the shared evaluator + gate

**Scientific question:** Is the candidate ranking an artefact of one structure generator? Independently generated structures for the same frozen panel, each with its own matched native control, test predictor-family dependence.

| Predictor | Env / checkpoint (all verified-runnable-now at import/weights/env level; **no run performed**) | Specific adapter / prerequisite | Priority / resource |
|---|---|---|---|
| ABB3 | `igdesign` `/home/boltzmann10/anaconda3/envs/igdesign/bin/python` (Py 3.11.18, torch 2.15.0+cu132); repo commit `18e4058015a39c5405c08a0d5629cf302627b253`; ckpt `.../plddt-loss/best_second_stage.ckpt` sha `421aa6c5...`; code `run_abb3_lib.py` | `ConfigDict` safe-globals; atom37 → PDB; native row Fv 0.5498 | First backup after A; GPU lock, serialize |
| ABB3-LM | same `igdesign` env/repo; ckpt `.../language-loss/best_second_stage.ckpt` sha `16be44c6...`; code `run_abb3lm_only.py` + `run_abb3_lib.py` | offline ProtT5 cache `models--Rostlab--prot_t5_xl_uniref50`; wrapper pops offline flags; VRAM **unmeasured** | After ABB3; may be blocked by VRAM under 2 GiB reserve |
| ESMFold | `igdesign`, esm 2.0.1; ckpt `/home/boltzmann10/.cache/torch/hub/checkpoints/esmfold_3B_v0.pt` sha `03ed22c0...`; code `run_esmfold_lib.py` | drop 25×G linker residues before Fv mapping; ~15-20 GB typical peak, **not qualified under 2 GiB reserve** | Last and conditional; do not launch without an explicit lock/headroom decision |

Stages per predictor: `QC<n>-GEN-NATIVE` → `QC<n>-GATE` (own published row: ABB3 Fv 0.5498 / ABB3-LM 0.6509 / ESMFold 1.1768, plus per-region rows) → `QC<n>-GEN-PANEL` (13 members) → `QC<n>-SCORE` (same QEVAL) → `QC<n>-COMPARE` (per-predictor tables; **no averaging across predictors**, no affinity inference). All predictions are sequence-only; the receptor chain R remains an evaluator/reference property. A failed native control disables that predictor's paper-comparable claim but keeps its within-run rows.

**Prerequisites that block C:** QEVAL + frozen tolerance; safe-globals handling; offline ProtT5 cache functioning without live network; ESMFold linker-drop correctness; measured VRAM/RAM headroom under the shared 2 GiB reserve. Every predictor is serialized under the GPU lock — outstanding service records or multiple seeds are **not** parallel distinct workflows.

## 3. Native-control gate (identical in A/B/C)

Score **unmodified Spesolimab VH119/VL108** under the exact candidate settings (predictor + checkpoint + env + code hashes + seeds/settings + reference geometry + QEVAL atom set/map/alignment/bounds) **before any candidate scoring**.

| Predictor | HCDR1 | HCDR2 | HCDR3 | HCDR123 | Fv |
|---|---|---|---|---|---|
| ABB2 | 0.6209 | 0.3009 | 0.6636 | 0.5699 | 0.3777 |
| ABB3 | 0.6263 | 0.3967 | 1.1363 | 0.8428 | 0.5498 |
| ABB3-LM | 1.1884 | 0.7102 | 1.2133 | 1.0856 | 0.6509 |
| ESMFold | 1.0185 | 0.6513 | 3.3469 | 2.2844 | 1.1768 |

(Å, lower; source-reported released positive-control rows, not Task15-repair measurements.)

- **PASS** = reproduces that predictor's row within a tolerance MAIN freezes in advance from the source evaluator definition. Only then are candidate-vs-paper claims permitted.
- **FAIL** = no paper-equivalent comparison; report `within-run candidate-vs-local-control`, labelled predictor-specific; keep the discordant predictor and do not select a favorable one.
- No numeric tolerance is supplied in this proposal: none is documented in the supplied evidence, and deriving one from a single observed run is explicitly disallowed. This is an open blocking prerequisite, not a measured value. Task16 local controls did not reproduce their published rows, so paper-equivalence is not automatic.

## 4. Prospective FROZEN AMENDMENT proposal (requirements only — NOT executed measurements)

 MAIN must freeze every item **before** any structure generation or scoring. Machine-readable twin: `frozen_amendment_proposal_task15.json` in this directory.

1. **Evaluation settings:** 6U6U H/L/R context; native VH119/VL108; Fv; backbone N/CA/C/O; single Kabsch on VH+VL framework excluding VH CDRs and VL 24-34/50-56/89-97; regions measured in the common frame, **no refit**; bounds 0-based HCDR1 25-32, HCDR2 50-57, HCDR3 96-107, HCDR123 union, Fv; Å, lower; exact-sequence assertion before scoring; missing atoms/values = not-applicable, not zero.
2. **Matched native control:** unmodified Spesolimab pair, identical settings, published row of the chosen predictor as gate target; tolerance to be derived from the source evaluator definition and frozen by MAIN (no numeric value asserted here); gate receipt required before candidate scoring; FAIL → within-run label only.
3. **Sampling budget / seeds:** fixed panel of 13 (no expansion, no subsampling). MAIN must declare per-predictor seed(s), model count, determinism and aggregation (mean ± spread if >1 seed) and score the native control with the same seed set. Frozen generation stays untouched: IgDesign seed 0, 1-shot and best-of-100, AntiBMPNN seed 37 / 40 seqs / `antibmpnn_020` / temp 0.1 / noise 0.0. No new generation. AntiBMPNN panel labels follow **descending reported generation score** (score is a negative log-likelihood); preserve, do not invert or reinterpret as best-likelihood winners.
4. **Ranking / selection:** E4 rules frozen already — top-3 distinct per route, IgDesign ascending CE loss, AntiBMPNN descending generation score, native VL and framework preserved, 1-shot/best-of-100 AAR separate. Structural scores are diagnostic under this amendment; using them as an E4 selection rule would be a *separate* prospective amendment requiring its own freeze.
5. **Outputs:** metrics.json and benchmark_comparison.csv with explicit scope columns (source-reported / computed / predicted / unavailable / not-applicable), per-predictor values and per-sample spread preserved; no averaged affinity, no predicted KD, no composite score, no functional/affinity claim. PACKAGE flips only when all five deliverables exist at `results/il36r_results/` with verified hashes + E3/E3b/E4 receipts + authentic post-validation review.
6. **Boltz2:** 13 accepted/unknown jobs remain pending; no resubmit, cancel, new foreground wait or poll script. Local scores are independent-method, clearly labelled; never called Boltz2 or paper-equivalent unless the gate PASSes. Reconcile any Boltz2 outputs if they later arrive, without deleting the local branch.

## 5. Conditional priorities and explicit recommendation

- **Recommend Graph A first.** This is a readiness/risk choice, **not** a claim that ABB2 is scientifically superior: ABB2 has the shortest adapter path (pinned env + 4 pinned checkpoints, no linker removal, no ProtT5 offline dependency), a published native row for the gate, and the lowest measured setup risk. It directly answers the repair objective with the least unqualified machinery.
- **Graph B second** as a bounded discriminator of the one uncertainty Graph A cannot settle locally (evaluator identity). It is worth running precisely because it can produce a clean negative result about source-row reproducibility.
- **Graph C third**, conditionally and per-predictor in the order ABB3 → ABB3-LM → ESMFold, as independent validation of predictor-family dependence. ESMFold is likely blocked under the 2 GiB-reserve policy; report that blocker rather than forcing a launch.
- **No winner and no universal count are imposed.** A/B/C are not head-to-head comparable under a common protocol, and released source-reported rows cannot rank method families. Do not add re-seeded runs as extra workflows.

## 6. Honest outputs, negative outcomes and blockers preserved

- A failed native-control gate, a non-reproducible source row, an ESMFold VRAM block or a missing Boltz2 metric are **scientific outcomes/blockers**, not reasons to delete a branch or select a favorable predictor.
- Keep partial W5/PACKAGE state explicit: W5 panel + 13 jobs are real but metrics absent; PACKAGE has none of the five deliverables.
- Preserve Predictor disagreement, missingness (not zero) and scope separation; do not equate computational recovery/scRMSD with binding or function.
- Denied grant (`skill_view boltzmann:tools` not selected for specialist; MAIN tool snapshot 0 entries; 130 catalog job names but no native scRMSD callable confirmed) was **not** bypassed. Any live grant decision belongs to MAIN.

## 7. Finding-to-stage traceability (original IDs preserved)

| Original finding | Linked stage / decision in this portfolio |
|---|---|
| bench.1, bench.2 | Q0-MAP, QEVAL, QA/B/C-SCORE; protocol separation in outputs |
| bench.3, scoutf.5 | §3 native-control gate (blocking prerequisite for all graphs) |
| bench.4, bench.5 | Q0-LEDGER; W5/PACKAGE partial state (no resubmission) |
| bench.6, scoutf.2, scoutf.3 | QEVAL requirement set; rejection of Task16 `compute_scrmsd.py` as non-transferable |
| bench.7 | §4 sampling/seeds/ranking; AntiBMPNN descending-score labels preserved |
| scoutf.1 | verification scope: authoritative bench hash `8209f516...` (stale `e21e7199...` not reused) |
| scoutf.4 | QA-GEN-PANEL staging gap; ABB2 wrapper path adaptation |
| scoutf.6, scoutf.7 | Graph C prerequisites; no predictor run performed during qualification |
| ANTIGEN-R03/R04/R05/R07/R08/R12/R13 | Q0-MAP residue map, masks, receptor +1 offset, glycan/disulfide and context limits in report |
| ANTIGEN-R10 | §3 released rows as source-reported gate targets; scope separation |
| WORKFLOW-R07/R08/R11/R13 | §5 distinctness and priorities; §4 endpoints; §1/graph lock behaviour; §6 value classes |
