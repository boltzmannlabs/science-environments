# Execution-ready multi-workflow plan — task_003_pd1_framework_guided_cdr_design

**Plan ID:** WP-task003-v1 · **Composed:** 2026-11-19 (UTC) · **Specialist:** antibody-workflow-scientist (leaf, coordinator monoclonal-antibody-design, run sa-0-e3e917db; this subagent run sa-0-7b12bb1e)
**Inputs:** reviewed `research/antigen_dossier.md`(+.json), `research/tool_evidence.md`(+.json, 13 tools T1–T13), `research/evidence_review.md` (verdict: fit for composition; corrections carried: **H965 VH = 117 aa**, **D12 VH portion = residues 1–118**), `research/sources/*` (46 hashed files).
**Status:** planning artifact — no generation/evaluation executed. `ready_to_execute: false` until S0 prep gates pass.

Machine-readable copy: `research/workflow_plan.json` (same content, structured).

---

## 1. Frozen design contract (from dossier §2/§5/§6 + task spec)

| Element | Frozen value | Source |
|---|---|---|
| Framework | Paper Table 1 eight FR segments, verbatim (IGHV3-23*01-consistent FR + IGHJ4*02/IGKJ1*01 J-parts). **No framework edits; VH/VL pairing protected.** | dossier §2; review F1/F4 |
| Editable | CDR-H3 (len 7–18) and CDR-L3 (len 9–11) fully designable; CDR-H1/H2/L1/L2 germline (protocol default) or ≤2 aa deviation (H965 precedent) | dossier §6 |
| Germline CDRs (non-designable default) | H1 `GFTFSSY`, H2 `SGSGGS`, L1 `RASQSISSWLA`, L2 `DASSLES` | dossier §2/§6 |
| Antigen | human PD-1 Q15116 mature 25–150 context; **4ZQK chain B** = ligand-competition reference; **5IUS never used** (mutant, N74G) | dossier §1/§4, C4 |
| Epitope mask | 26-residue 4ZQK PD-1/PD-L1 footprint: F63 V64 L65 N66 Y68 S73 N74 Q75 T76 D77 K78 L79 A80 A81 P83 E84 G124 I126 S127 L128 A129 P130 K131 A132 Q133 I134 (UniProt numbering) | dossier §5; `sources/pd1_interface_residues.json`; review F5 |
| Comparators | H965 (VH 117 aa + VL 108 aa; KD 81.6 nM) performance comparator; D12 (VH 1–118 + VL) sequence comparator. **Scored in-pipeline, labelled separately; never design inputs.** | dossier §3; review F2/F3 |
| Benchmarks | AUROC 0.76 / EF1% 7.41 / AUC 0.95 / AAR 0.317 are **panel-level aggregates** — separate labelled records, never candidate-level | dossier C6; review F7 |
| Claim discipline | Epitope overlap = **competition hypothesis**, not blockade; SPR/cell competition is the only functional demonstration | dossier §5 |
| Selection freeze | Ranking rule + shortlist size declared here (§7), BEFORE any held-out outcome inspection | task spec |

**Sequential (Chothia-segment) CDR position arithmetic** — exact, derived from Table 1 segment lengths; no insertion-code hazard; used for all 1-based masks:

- VH = FR-H1(1–25) · H1(26–32) · FR-H2(33–51) · H2(52–57) · FR-H3(58–98) · **H3(99 … 98+Lh)** · FR-H4(11 aa). Placeholder Lh=9 → H3 = 99–107, VH = 118 aa.
- VL = FR-L1(1–23) · L1(24–34) · FR-L2(35–49) · L2(50–56) · FR-L3(57–88) · **L3(89 … 88+Ll)** · FR-L4(10 aa). Placeholder Ll=10 → L3 = 89–98, VL = 108 aa.
- Placeholder CDRs for stage-0 build: germline where defined; **H3 placeholder `GGGSGGGSS` (9 aa), L3 placeholder `GGGSGGGSGS` (10 aa)** — neutral gly/ser protocol constants (fully redesigned in every lane), chosen to avoid importing comparator sequence material. Disclosed as protocol choice, not evidence.

**Chain/naming convention (frozen):** stage-0 and all derived complex PDBs use chains **H (VH), L (VL), A (PD-1)**; antibody chains numbered sequentially 1..N as above (Chothia-segment order); PD-1 chain numbered in UniProt precursor numbering where possible — if a tool outputs sequential numbering, the remap rule is **UniProt = 24 + sequential index** for the 25–150 construct (verify per structure at S0.gate).

---

## 2. Stage-0 — positioned Fab–PD-1 complex (shared dependency of W1/W2/W3)

**Requirement:** W1 (AntiBMPNN) and W2 (IgDesign) are fixed-backbone inverse folders; W3 (DiffAb) conditions on complex pose (does **not** dock — T4 limitation). All need a complete, positioned H/L/A complex with our exact framework sequence.

**Chosen approach (evidence-based): Protenix reference-positioning as primary** (T5; tool_evidence: "doubles as stage-0 reference-positioning producer… mirrors the boltzmann-workflow-design doctrine: Boltz2/Protenix reference-positioning as stage 0 when no experimental complex is pre-staged"). Protenix predicts the full complex from **sequences** — no graft/numbering hazards, output backbone carries our exact numbering and placeholder CDR lengths, which makes downstream 1-based masks exact.

| Node | Detail |
|---|---|
| **S0.prep** | Build `runs/S0_stage0/tasks.json`: sequences for VH (Table-1 FRs + germline H1/H2 + H3 placeholder 9 aa), VL (FRs + germline L1/L2 + L3 placeholder 10 aa), PD-1 Q15116 25–150 (from `sources/Q15116.txt`). Adapter: script from `sources/derived_sequences_and_analysis.json` framework fields + UniProt FASTA; assert FR bytes == Table 1, VH=118/VL=108/PD-1=126 aa. MSA route: **analyst to confirm at prep** (options in risk R3). |
| **S0.run** | `protenix pred -i tasks.json -o runs/S0_stage0/prot -n protenix_base_default_v1.0.0 -s 101,102,103` (3 seeds × 5 samples; recorded T5 CLI recipe). Env: base `/home/boltzmann10/anaconda3/bin/protenix` or `protenix_fresh`. **Memory safeguard:** one heavy GPU job at a time; chunk seeds if OOM (run seeds singly); weights already local (no download). Output: mmCIFs + summary_confidence JSON per seed. |
| **S0.select** | Convert mmCIF→PDB (`scripts/mmcif2pdb.py` per T5 record). For each of 15 poses: compute antibody→PD-1 contact set (Cα<10 Å, same criterion as dossier §5, via gemmi as proven in dossier §9) and **epitope-overlap fraction** = fraction of PD-1-contact residues within the 26-res mask; read ipTM from summary JSON. Select pose maximizing (epitope-overlap fraction, then ipTM). **Gate: overlap ≥ 1/3 (9/26)**; below → fallback lane. Rename chains H/L/A, freeze as `runs/S0_stage0/stage0_complex.pdb` + `stage0_pose_report.json`. |
| **S0.gate** | Assertions: chain identities/order; VH/VL sequence == submitted; PD-1 sequential↔UniProt map recorded; FR Cα RMSD sanity across seeds (SVDSuperimposer on antigen Cα, per T5 recipe); no 5IUS-derived input anywhere (trivially true — inputs are sequences). |
| **S0.graft (fallback 1)** | Thread study framework onto **5GGS** VH/VL variable-domain geometry (2.0 Å experimental; pembrolizumab orientation overlaps the ligand-competition epitope per dossier §5 5GGS footprint; PD-1 chain Y is WT 26–150): ANARCI-number donor VH/VL, superpose FR regions, mutate residue identities to study-FR sequence keeping backbone, reconcile donor-CDR/placeholder length mismatch by truncation/extension + local relax; keep PD-1 untouched. Verify FR RMSD ≤ 1.5 Å (protocol threshold). Discloses pembrolizumab-geometry bias. |
| **S0.boltz2 (fallback 2)** | Local Boltz2 (env `struct-filter`, offline single-sequence A3M per chain — T9 verified pattern) on the same three-chain input; same S0.select rule. Use if Protenix MSA or CCD DB blocks (R2/R3). |

DiffAb as positioner was **rejected**: it requires a pose as input (does not dock) — cannot create one (T4 limitation).

---

## 3. Design workflows

### W1 — Local AntiBMPNN inverse-folding CDR redesign (fixed backbone)

**Method class:** antibody-tuned MPNN inverse folding (T2). **Distinctness:** sequence-only redesign on fixed backbone with antibody-aware architecture — no backbone movement, no diffusion, no LM (tool_evidence §2 distinctness audit).

| Node | Detail |
|---|---|
| **W1.prep** | Input: `runs/S0_stage0/stage0_complex.pdb`. Adapter: task009 **v3 adapter** (`sources/S6_task009_antibmpnn_local_v3.py`): keyed-bulk ANARCII domain_backend with **PD-1 chain A injected as fixed-context chain_type F** (else PDCD1 ECD IgV-like trips `Expected exactly one heavy/VHH domain` — T2 input_contract); pre-inference domain asserts; unique output dir, no rmtree. Renumber H/L sequentially (§1 arithmetic holds: H3 99–107, L3 89–98). |
| **W1.design** | JobRequest per `sources/S4_antibmpnn_service.py` + proven S5 manifest pattern: `chains_to_design ["H","L"]`, `residue_positions_to_design {H: [99–107], L: [89–98]}` (1-based, submitted-PDB numbering; expand to explicit integer list as in S5), `generation_count 32`, antigen chain fixed via `fixed_chains_by_pdb {stage0_complex: ["A"]}`. Service-fixed: model `antibmpnn_020`, T=0.1, noise=0, seed=37 (cannot be changed — T2). Runner: `python3.12 -u Running_AntiBMPNN_run.py` pattern (S5 COMMAND line; exact runner path **analyst to confirm at prep** against `sources/S5` provenance). **Memory safeguard:** weights ~20 MB, minutes-scale (40 gens proven task009); batch = the 32 generations in one manifest run; OOM fallback → split generation_count into 2×16 manifests. |
| **W1.collect** | Outputs: FASTA per sample + metrics CSV + zip + manifest under `runs/W1_antibmpnn/`. Post: length/scan-shift diff discipline vs submitted PDB (T2 adapter pitfall), framework byte-assert, dedupe → `runs/W1_antibmpnn/w1_candidates.fasta` + `w1_collect.json` (≤32 seqs, expect H3 len 9 / L3 len 10 — fixed-backbone keeps lengths). |

### W2 — Local IgDesign antigen-conditioned LM inverse folding (fixed backbone)

**Method class:** ESM-2 3B LMDesign masked-reconstruction inverse folding with antigen cross-attention (T1). **Distinctness:** protein-language-model family, antigen-conditioned sampling + CE-loss ranking — different model family and conditioning from W1's antibody-tuned MPNN (T1 selection_reason).

| Node | Detail |
|---|---|
| **W2.prep** | Input: same `stage0_complex.pdb` (alternative context if S0 fallback used — record which). Adapter: **fp16 6-patch wrapper** per `sources/S3_local-igdesign-runs.md` (map_location cuda, fp16 ESM load + `model.half()`, fp16 Feature-object casting, autocast sampling, fp16-safe sentinel; patch `predict.py`'s hardcoded `/home/ubuntu` sys.path per S2). Env `igdesign`, PYTHONPATH to repo src. Design positions: **0-based IMGT within truncated variable domain** — map H3/L3 via the dataset's own `add_immunoglobulin`/`annotate_chain`, verify by reproducing native CDR extraction (S3; top silent-failure risk). Config: `condition_on_light_chain: true`, `condition_on_antigen: true`, `predict_light_chain: false` (T1 input_contract). Sampling temperature/budget = run's own declared protocol (S3 rule — declare in run config; **analyst to confirm exact predict.py flags at prep with CLI help**). |
| **W2.design** | 32 samples, sequential scopes (S3). **Memory safeguard:** peak ~17.5 GB GPU fp16 — **mandatory one-heavy-job-at-a-time**, nothing else on GPU; load ~40 s, 32 samples ≈ <1 min (100 ≈ 1–2 min, S3); if CPU-RAM OOM during load → re-check patches 1–2 (fp16 + low_cpu_mem_usage), do not retry fp32. |
| **W2.collect** | Outputs: sampled sequences + CE loss + AAR per candidate → `runs/W2_igdesign/w2_samples.csv`. Post: **rank by CE loss; AAR reported as separate column, never merged** (S3 pitfall); framework byte-assert; trim to ≤32 → `w2_candidates.fasta` + `w2_collect.json`. |

### W3 — Local DiffAb SE(3) diffusion CDR backbone+sequence codesign

**Method class:** SE(3) diffusion co-design of CDR backbone + sequence, complex-pose-conditioned (T4). **Distinctness:** the only local lane that **moves backbone** and can change CDR length — orthogonal failure modes to W1/W2 (tool_evidence §2).

| Node | Detail |
|---|---|
| **W3.prep** | Input: `stage0_complex.pdb`. Adapter: **Chothia renumbering step before design** (T4 recorded pattern from proven run); keep native + chothia copies (S7/S8 pattern). Config yml modeled on `sources/S9_lcat_diffab_run_config.yml`: `checkpoint: …/trained_models/codesign_multicdrs.pt`, `sampling: {seed: <freeze at run, e.g. 20261119>, sample_structure: true, sample_sequence: true, cdrs: [H_CDR3, L_CDR3], num_samples: 32}`, `dataset.test.type: custom_exact_cdr` (exact dataset-entry fields for the PD-1 complex **analyst to confirm at prep** from repo config templates; proven run used `codesign_single.pt` + H_CDR3 only — multicdrs checkpoint present and hashed, combination unverified). Fallback: two `codesign_single` runs (H_CDR3; L_CDR3). |
| **W3.design** | `design_pdb.py` entry (S8) in env `diffab`. **Memory safeguard:** 32 samples proven on this exact GPU (2026-11-14, 5BV7); keep 32; OOM fallback → 2×16-sample runs with different seeds; one heavy job at a time. |
| **W3.collect** | Outputs: designed complex PDBs + CDR sequences + log under `runs/W3_diffab/out_h3l3_n32/`. Post: **verify by framework-RMSD superposition, never tool-side CDR RMSD alone** (T4 pitfall); CDR-length window check (H3 7–18, L3 9–11 — length drift is possible here); extract VH/VL → `w3_candidates.fasta` + `w3_collect.json` (≤32). |

### W4 — Boltzmann platform `epitope_abgen` (CONDITIONAL lane, grant-unknown)

**Method class:** epitope-conditioned CDR backbone regeneration, remote (T6). **Distinctness:** only tool in any tier **directly epitope-conditioned** (`mask_cdrs` + `epitope_residues`) — most literal match to the epitope-directed objective (T6 selection_reason). **Conditional on:** upload grant/credits confirmed by coordinator+user; not part of the guaranteed 3-lane minimum.

| Node | Detail |
|---|---|
| **W4.prep** (cond) | Split `stage0_complex.pdb` into antibody (H+L) and antigen (A) files in one frame. Adapter: `epitope_residues` = chain-qualified strings in **original uploaded-PDB numbering** (not UniProt): if antigen file keeps UniProt numbering → `["A:63","A:64",…,"A:134"]` from the 26-res mask; if sequential → apply the frozen 24+offset map. Plain strings only (JSON objects/spaces fail validation); diff echoed payload vs intended (T6 adapters). Args from S10/S12: `mask_cdrs: "hcdr3"` (primary; `all_cdrs` variant recorded), `samples_per_task: 16` (max 16), `seed: <freeze>`, `max_tokens: 384` (32–416 range). Use **PDB branch only** (prepared-feature `.pt` route execution-blocked — T6). |
| **W4.submit** (cond) | Single `boltzmann_submit(job_name="epitope_abgen", …)` per frozen contract; retain job name + doc ID; poll only that job. Known failure modes: generation crash (exit 2, min_finite_coordinate_rate) and 404 "No Output Found" limbo — **never resubmit an accepted doc**; if epitope_abgen stalls terminally → designed alternative `agcdr_diff` (T7: pre-positioned antibody+antigen PDBs, `num_samples ≤ 100`, `num_steps 50`; backbone-only → needs downstream sequence design, would route winning backbones through W1 masks). |
| **W4.collect** (cond) | `boltzmann_download` artifacts → `runs/W4_platform/`; verify actual counts (≤16); sequence-design step needed for backbone-only outputs → W1-style AntiBMPNN pass on returned backbones (optional; record as post-step). |

---

## 4. Shared evaluation stage (E) — all lanes pooled

**Engines:** Protenix local (T5, primary) + Boltz2 local (T9, cross-check) + local computations from actual outputs. Comparators H965 and D12 run through the **same** pipeline with `label: comparator`.

| Node | Detail |
|---|---|
| **EV.prep** | Pool candidates: `w1/w2/w3(/w4)_candidates.fasta` + H965 VH/VL + D12 VH/VL (from `sources/derived_sequences_and_analysis.json`; lengths per review corrections). Each record: `candidate_id`, `workflow`, `label ∈ {candidate, comparator_H965, comparator_D12}`, CDR calls (ANARCI, Kabat + Chothia), generator metadata (model, seed, CE loss where available). Output `runs/EVAL/ev_manifest.json`. |
| **EV.gateseq** | Sequence gates (cheap, before any GPU): (a) FR byte-identity to Table 1 all 8 segments; (b) CDR length windows (H3 7–18, L3 9–11; H1 7, H2 6, L1 11, L2 7 Chothia); (c) pairing intact (both chains present); (d) liability scan on CDRs: new Cys (task_001 rejection gate, T2), N-glyc motif N-X-S/T, NG/NS deamidation, Met oxidation, consecutive liability flags — computed locally with a simple script; comparators bypass gates but liabilities reported. Output `runs/EVAL/ev_gateseq.csv`. **Evaluation cap:** if >48 candidates pass, retain top 48 by frozen pre-eval priority (generator CE loss for W2; for W1/W3 — deterministic order: interface-contact count on the design-pose structure, then candidate_id) — cap declared here, before outcomes. |
| **EV.protenix** | For each retained record: tasks.json (VH, VL, PD-1 25–150; identical chain order/construct for reference and candidates — matched conditions), `protenix pred … -s 101,102,103` (3 seeds × 5 samples). **Memory safeguard:** one candidate at a time, chunked seeds on OOM; CCD DB check first (R2). Outputs → `runs/EVAL/protenix/<cand_id>/`; per record: best-of-seeds ipTM, pLDDT, mean pLDDT of CDR residues, per-seed antigen-Cα RMSD (SVDSuperimposer). |
| **EV.boltz2** | Cross-check **shortlist + comparators only** (see §7 sizes): YAML/FASTA (CLI rejects `.json`; ids `CHAIN|protein`), offline single-sequence A3M per chain, identical chain layout; outputs `confidence_*.json` (iptm, pair_chains_iptm) → `runs/EVAL/boltz2/`. Concordance = sign agreement of Protenix vs Bolt2 ranking on the shortlist. |
| **EV.iface** | From actual predicted structures (best Protenix pose per record): paratope set (antibody residues with Cα<10 Å to PD-1), **epitope-overlap fraction** vs 26-res mask (same criterion as dossier §5), contacts (Cα–Cα<6 Å), H-bond/salt-bridge counts per T5 recipe; glycan-proximity flag for contacts within 8 Å of N49/N58/N74/N116 (dossier C8 — absence of modeled glycan is not accessibility). Output `runs/EVAL/ev_iface.csv`. |
| **EV.seqmetrics** | H965/D12 distances per candidate: CDR-H3/L3 edit distance (Kabat definitions, ANARCI), CDR-H3 length差, FR identity %; **D12 distances computed with its IGKV1-39 VL noted** (C9 — never scored against IGKV1-5 as if shared). Novelty flag: CDR-H3 edit distance <3 to either comparator → `near_duplicate: true` (flag, not exclusion). Output `runs/EVAL/ev_seqmetrics.csv`. |
| **EV.select** | Apply frozen rule (§7). Output `runs/EVAL/shortlist.csv`. |
| **EV.report** | Assemble deliverables (§6). |

---

## 5. Distinctness rationale (summary; per tool_evidence §2/§3)

| Lane | Family | Backbone | Conditioning | Why scientifically distinct |
|---|---|---|---|---|
| W1 | antibody-tuned MPNN (T2) | fixed | complex context, fixed antigen chain | sequence-only, antibody-specific architecture; proven mask discipline |
| W2 | ESM-2 3B LMDesign (T1) | fixed | antigen cross-attention + paired light chain | protein-LM family; CE-loss ranking; different inductive bias than MPNN |
| W3 | SE(3) diffusion (T4) | **moves** | complex pose | explores CDR conformation+length space; orthogonal failure modes |
| W4 | epitope-conditioned diffusion (T6, platform) | moves | **explicit epitope residue list** | only directly epitope-conditioned option; conditional on grant |

Plain ProteinMPNN (T3) was assessed and **excluded**: only the antibody-tuned `abmpnn.pt` weight exists locally — running it would pseudo-duplicate W1's method class, not add a distinct lane (tool_evidence §2). T13 platform tools excluded (no antigen conditioning / H-chain-only / unpaired).

---

## 6. Deliverables mapping (task spec)

| Deliverable | Producer node | Path |
|---|---|---|
| `designed_sequences.fasta` | W1/W2/W3(/W4).collect + EV.prep | `runs/designed_sequences.fasta` |
| `metrics.json` | EV.iface + EV.seqmetrics + EV.protenix/boltz2 summaries | `runs/metrics.json` |
| `shortlist.csv` | EV.select | `runs/shortlist.csv` |
| `benchmark_comparison.csv` | EV.report — candidate-level metrics + **separately labelled** panel-level published aggregates (0.76/7.41/0.95/0.317), never head-to-head | `runs/benchmark_comparison.csv` |
| `report.md` | EV.report | `runs/report.md` |

All inputs/configs/logs under `runs/{S0_stage0,W1_antibmpnn,W2_igdesign,W3_diffab,W4_platform,EVAL}/`.

---

## 7. Frozen evaluation protocol + selection rule (declared BEFORE any held-out outcome inspection)

**Eligibility gates (hard, evaluated first):** FR byte-identity · CDR length windows · pairing intact · no new-Cys in CDR · no new N-glyc motif in CDR. Comparators exempt from gates (labelled).

**Ranking (lexicographic, candidates only):**
1. Protenix best-of-seeds **ipTM** (Fab–PD-1, matched conditions) — primary endpoint.
2. **Epitope-overlap fraction** ≥ 1/3 (tie-break; higher better) — competition-hypothesis support, reported as hypothesis.
3. Bolt2 **iptm concordance** (sign agreement with Protenix ordering on shortlist).
4. Liability count (fewer better) — reported, not gating beyond new-Cys/N-glyc.
5. CDR-H3 edit distance to comparators (larger better; `near_duplicate` flag if <3).

**Shortlist size: 10 candidates overall, max 4 per workflow lane** (diversity preservation). Comparators H965/D12 scored in the same pipeline, labelled, excluded from shortlist slots; their metrics anchor the comparison tables. No composite weighted score; no mixed-unit aggregation; point estimates not claimed significant. **Aggregate published metrics never used to rank candidates.**

**Candidate-count budget (GPU-feasible on RTX 3090, one heavy job at a time):** W1 32 · W2 32 · W3 32 · W4 ≤16 (conditional) → ≤112 raw; after EV.gateseq, **cap 48 Protenix-evaluated**; Bolt2 on 10 shortlist + 2 comparators.

---

## 8. Risk register (per node) and fallbacks

| ID | Node | Risk | Fallback |
|---|---|---|---|
| R1 | S0.run, EV.protenix | Protenix OOM / GPU contention | chunk seeds (run −s singly); one-heavy-job rule; retry after GPU idle check |
| R2 | S0.run, EV.protenix | **CCD DB stale** under `/home/boltzmann10/common/` → inference dies; re-download NOT permitted | pre-check DB before first inference; if stale → **Bolt2-local becomes evaluator/positioner** (S0.boltz2 / EV.boltz2 primary) |
| R3 | S0.run, EV.protenix | MSA route unresolved (server vs reuse vs single-seq — unverified in this install) | analyst to confirm at prep with CLI help; else Bolt2 offline-A3M lane (verified pattern) |
| R4 | S0.select | blind positioning lands off-epitope (overlap <1/3) | S0.graft (5GGS geometry threading, disclosed bias) then re-select |
| R5 | W1.prep | ANARCI domain trip on PD-1 chain | v3 adapter fixed-context chain_type F injection (S6) — designed-in countermeasure; assert before inference |
| R6 | W1.design | runner path/CLI drift vs S5 provenance | confirm at prep against S5/S6; do not guess module names |
| R7 | W2.prep | 0-based IMGT mapping error (silent) | verify via native-CDR reproduction through dataset's own annotate path (S3) before sampling |
| R8 | W2.design | fp16/CPU-RAM OOM | mandatory 6-patch wrapper; never retry fp32; sequential scopes |
| R9 | W3.prep | multicdrs+custom_exact_cdr combination unverified | fall back to two codesign_single runs (H_CDR3, L_CDR3 separately) |
| R10 | W3.collect | CDR length drift outside windows | length-window gate at collect; out-of-window samples retained but flagged, not pooled |
| R11 | W4.* | grant unknown; 404-limbo; generation crash | conditional lane only; never resubmit accepted doc; T7 `agcdr_diff` as designed alternative; absence does not reduce 3-lane minimum |
| R12 | EV.boltz2 | env/YAML format rejects (`.json` ext, id format) | use recorded YAML/FASTA + `CHAIN|protein` ids (T9 contract) |
| R13 | all | env missing at runtime | verified envs only: `igdesign`, `diffab`, `proteinmpnn`, `protenix_fresh`, `struct-filter`, `abmpnn_gpu`, base py3.12; **`pxdesign` does not exist** — no node depends on it |
| R14 | W1/W3 collect | comparator contamination | H965/D12 sequences exist only in EV.prep comparator records; assert candidates' CDR-H3 edit distance ≥1 to both |

---

## 9. Execution order (dependencies)

```
S0.prep → S0.run → S0.select → S0.gate
   │ (fail → S0.graft → S0.select'  or  S0.boltz2 → S0.select'')
   ▼
[sequential, one heavy GPU job at a time]
W1.prep → W1.design → W1.collect
W2.prep → W2.design → W2.collect     (W2.prep can overlap W1.design on CPU)
W3.prep → W3.design → W3.collect
(W4.prep/submit/collect — remote, may run in parallel once grant confirmed)
   ▼
EV.prep → EV.gateseq (cap 48) → EV.protenix (per-record, chunked)
   → EV.iface + EV.seqmetrics (local, from actual outputs)
   → EV.select (frozen rule §7) → EV.boltz2 (shortlist+comparators)
   → EV.report (deliverables §6)
```

## 10. Items marked "analyst to confirm at prep with CLI help" (not fabricatable from evidence)

1. Protenix MSA route (server / reuse / single-sequence) and exact tasks.json field spellings beyond the recorded `sequences[].proteinChain {count, sequence, modifications}` (T5).
2. AntiBMPNN exact runner script path/CLI for this repo copy (S5 records the pattern `python3.12 -u Running_AntiBMPNN_run.py` + manifest COMMAND).
3. IgDesign predict.py sampling flags (temperature/budget) — declared protocol, confirm against CLI (S3/S2).
4. DiffAb `custom_exact_cdr` dataset-entry fields + multicdrs multi-CDR combination (S9/S8 show pattern, not full field list).
5. gemmi/ANARCI execution env for EV scripts (both proven locally in dossier work; which env — confirm at prep).
6. W4 `epitope_abgen` live grant/credits (coordinator/user) and final `mask_cdrs` variant (hcdr3 vs all_cdrs) at dispatch.

**Honesty bounds:** predicted complexes are models, not ground truth; interface metrics are not affinity; epitope overlap supports — does not demonstrate — ligand competition (dossier §5); platform panel metrics stay aggregate-labelled (C6); fp16 inference is memory-forced, not fp32-equivalent (S3). This plan is execution-ready but not executed; `ready_to_execute` flips only after S0 prep gates pass and the coordinator freezes the execution contract.
