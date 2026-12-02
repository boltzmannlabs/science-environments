# Tool evidence assessment — task_003 PD-1 framework-guided CDR design

**Assessment date:** 2026-11-19 (UTC) · **Subagent run:** sa-1-6979e4f2 · **Status:** research-only pass; no design jobs executed, no GPU inference run, no downloads, no installs.

Structured artifact: `research/tool_evidence.json` (schema-validated against `antibody-tool-evidence-selection/references/tool-assessment.schema.json`, draft 2020-12, on 2026-11-19). Source snapshots with sha256 in `research/sources/`. Resource check: `research/resource_check.txt`.

---

## 1. Resource check (captured 2026-11-19T16:49:15Z, before any GPU job)

- **GPU:** RTX 3090 24 GB, idle at check (9 MiB / 24576 MiB used, 0% util, no processes, 53 °C, driver 580.159.03, CUDA 13.0).
- **RAM:** 21 Gi total, **11 Gi available** (10 Gi in use, swap 2.2/8 Gi used) — forces fp16/map-location loading for IgDesign and batch-size-1 / chunked inference everywhere else.
- **Disk:** 379 GB free on the workspace volume.
- Hard rule carried into every workflow: **one heavy GPU job at a time**; batch-size limits and OOM fallbacks mandatory.

## 2. Ranked executable workflows (genuinely distinct method classes)

| Rank | Workflow | Method class | Generator | Evaluation | Readiness |
|---|---|---|---|---|---|
| 1 | **Local AntiBMPNN fixed-backbone CDR redesign** | Antibody-tuned MPNN inverse folding, explicit CDR masks | T2 | T5 + T9 | READY — weights + proven adapter on disk |
| 2 | **Local IgDesign antigen-conditioned CDR redesign** | ESM-2 3B LMDesign inverse folding w/ antigen cross-attention | T1 | T5 + T9 | READY (fp16 recipe, ~17.5 GB GPU) |
| 3 | **Local DiffAb CDR backbone+sequence codesign** | SE(3) diffusion, antigen-pose-conditioned | T4 | T5 + T9 | READY — needs stage-0 positioned complex |
| 4 | **Platform epitope_abgen epitope-conditioned CDR regeneration** (alt: agcdr_diff) | Epitope-conditioned diffusion | T6 (T7 alt) | T5 + T9 (+T10/T11 platform) | CONDITIONAL — upload grant + epitope list needed |
| E | **Evaluation workflow (all lanes pooled)** | Structure-prediction-scoring: matched Protenix (primary) + Boltz2 local (cross-check) | — | T5, T9 (+T11 developability) | READY — both weight sets verified |

Stage-0 dependency (shared): a positioned Fab–PD-1 complex. T5 (Protenix, 3 seeds × 5 samples, MSA-reuse recipe) or T9 (Boltz2, offline A3M) produces it; every generation lane conditions on it. This mirrors the boltzmann-workflow-design doctrine (Boltz2/Protenix reference-positioning as stage 0 when no experimental complex is pre-staged) — final input set comes from the sibling structure worker.

**Distinctness audit:** W1/W2 are different inverse-folding families; W3 moves backbones (diffusion); W4 is epitope-conditioned platform generation. No lane is a re-run of another's method. Plain ProteinMPNN (T3) was assessed as a control lane but is **not core-ranked**: only the antibody-tuned `abmpnn.pt` weight was found locally (`/home/boltzmann10/feb_work/ProteinMPNN/model_weights/`, sha256 `fd41b40e…`); vanilla v_48-020 weights were not at probed locations, so running it would pseudo-duplicate W1's method class rather than add a distinct control.

## 3. Per-tool readiness (verified on disk 2026-11-19)

### Tier A — local open-source (all paths absolute, hashes in JSON)

| ID | Tool | Location / env | Weights (sha256 prefix) | Status |
|---|---|---|---|---|
| T2 | AntiBMPNN service code | `/home/boltzmann10/agent_sci_boltpro_errors_tools/antibmpnn/` (base py3.12 or `abmpnn_gpu`) | 11 × `antibmpnn_000..100.pt` (~20 MB each; all 11 hashed, `020=3c1fbfae…`) | **available_unverified**; proven task009 execution (40/40 gated); fixed contract model 020 / T 0.1 / seed 37; needs domain_backend adapter because PD-1 ECD is IgV-like (would trip `Expected exactly one heavy/VHH domain`) |
| T1 | IgDesign (AbSci) | `/home/boltzmann10/agent_sci_boltpro_errors_tools/igdesign/` (env `igdesign`, PYTHONPATH to repo src) | `igdesign_acvr2b_holdout.ckpt` 11.5 GB + `igmpnn_acvr2b_holdout.ckpt` (`5ead311d…`) | **available_unverified**; import verified this session; fp16 6-patch recipe mandatory; 0-based IMGT position mapping is the top silent-failure risk |
| T4 | DiffAb | `/home/boltzmann10/Dileep_kumar/Rabies/design_setup/tool_repos/diffab/` (env `diffab`) | `codesign_single.pt` (`53d1c240…`), `codesign_multicdrs.pt` (`692113b6…`), fixbb, structure_pred | **available_unverified**; proven 32-sample H3 codesign on this GPU 2026-11-14; LCAT prior results are **not** reusable for PD-1 (code/config/weights only) |
| T5 | Protenix local | base `anaconda3/bin/protenix` 2.0.0 + env `protenix_fresh`; repo `/home/boltzmann10/Protenix_fresh_official` | `checkpoint/protenix_base_default_v1.0.0.pt` (`2b7d5a8b…`) + `protenix-v2.pt` | **available_unverified** (evaluation); CCD DB under `/home/boltzmann10/common/` must be intact or inference dies (re-download currently not permitted → Boltz2 fallback) |
| T9 | Boltz2 local | env `struct-filter` (boltz 2.2.1 CLI verified) | `~/.boltz/boltz2_conf.ckpt` (`090e82ac…`) + `boltz2_aff.ckpt` (`dcc5cd37…`) | **available_unverified** (evaluation); offline single-sequence A3M per chain |
| T3 | ProteinMPNN | `/home/boltzmann10/feb_work/ProteinMPNN/` (env `proteinmpnn`, torch 2.9.1+cu128 CUDA OK) | only antibody-tuned `abmpnn.pt` found | optional control; not core-ranked (see distinctness audit) |

### Tier B — Boltzmann platform (catalog snapshot 2026-11-19, `sources/S12…json`; catalog presence ≠ execution grant; nothing submitted)

| ID | Job name | Key inputs | Fit |
|---|---|---|---|
| T6 | `epitope_abgen` | antibody+antigen PDBs, `mask_cdrs` (hcdr3/heavy_cdrs/all_cdrs), `epitope_residues` `["A:23",…]` in **original PDB numbering**, `samples_per_task` 1–16, `seed`, `max_tokens` 32–416 | Best literal match to epitope-directed objective; grant-conditional; known 404-limbo / generation-crash failure modes; `.pt` prepared-feature branch execution-blocked |
| T7 | `agcdr_diff` | pre-positioned separate antibody/antigen PDBs (no docking), `num_samples` ≤100, `num_steps` ≤100 | designed same-operation alternative to T6 |
| T8 | `rfdiffusion_proteinmpnn` (RF-Antibody) | framework PDB + antigen PDB, `num_sequences`, `antibody_type=antibody` | recorded alternative; overlaps DiffAb niche |
| T10 | `Boltz2` | sequences, matched batch | remote fallback for T9 |
| T11 | `Antibody_Prediction` | VH/VL + scheme imgt | developability tier; note Antibody_Numbering scheme-casing deadlock → prefer local ANARCII |
| T12 | `stability-binding-ddg` | 2-chain A/B PDB + 1-based CDR ranges | optional shortlist tier; sign convention unresolved → raw values only |
| T13 | `CDR_Generator`, `Random_Antibody_Generation`, `Backbone_Generation`, `Antibody_Backbone_to_Sequence_Generation` | — | **EXCLUDED**: no antigen/epitope conditioning, H-chain-only (CDR_Generator), or unpaired libraries |

### Tier C — retrieval-discoverable

ToolUniverse has no live MCP/CLI in this session; no additional contract obtained. The Boltzmann catalog snapshot (S12) is the only tier-C evidence; recorded as an unavailable channel rather than guessed.

## 4. Blockers and unresolved items (stated plainly)

1. **`pxdesign` conda env does not exist** on this host (inherited context described it; `/home/boltzmann10/anaconda3/envs/pxdesign` absent, direct interpreter probe failed). All readiness labels are pinned to the verified envs above — no workflow depends on pxdesign.
2. **Platform lanes (W4, T10–T12): grant status unknown** — no submission attempted in this research-only pass; requires coordinator/user authorization and upload credits.
3. **Local humanness/perplexity endpoints BLOCKED** (task_001 evidence: AntiBERTy vs transformers 5.3.0 AttributeError; BioPhi OASis DB unconfigured). Unresolved; platform `Antibody_Prediction` is the only currently documented property route.
4. **Vanilla ProteinMPNN weights not found** → control lane conditional.
5. **IgDesign 11.5 GB checkpoint hash not recomputed** this pass (read-cost decision; small ckpt + file sizes recorded; recomputable on request).
6. **Protenix CCD DB integrity** must be checked before first inference (`/home/boltzmann10/common/`); if stale, no re-download is authorized → Boltz2-local becomes the evaluation fallback.
7. Sibling structure worker owns framework-sequence/PD-1-structure retrieval; this assessment deliberately excludes antigen facts.

## 5. Comparisons (qualitative, scientifically unordered)

*(Moved out of the JSON `comparisons` array — the schema requires ≥2 declared benchmark claims per entry and none exist locally for these pairs; retained here and in `sources/qualitative_comparisons_unstructured.json` per the skill rule that qualitative task-fit evidence stays in the report.)*

- **T2 vs T1** (same capability, different model families): unordered on accuracy — no matched PD-1 benchmark exists; ranked only on execution readiness.
- **T2 vs T4**: inverse folding vs diffusion codesign — distinct classes; pooled only after independent matched evaluation; unordered without a shared benchmark run.
- **T5 vs T9**: two independent structure-prediction scorers; ipTM-style scores are not on a shared calibrated scale; cross-evidence is qualitative only.
- **T6 > T7 > T8**: ordering is by literal epitope-conditioning fit, **not** accuracy evidence; catalog activity is not validation.

**Benchmark context (published, not reproduced):** virtual-screening AUROC 0.76 (745-antibody panel), top-1% enrichment 7.41, designed-antibody discrimination AUROC 0.95, epitope-informed CDR-H3 AAR 0.317 (SAbDab-22-DesignAb aggregate) — from Nature Comms s41467-025-67361-9 (tFold-lineage workflow; H965 = published comparator, not an input). These are panel/aggregate metrics; candidate-level scores from the workflows above must be reported separately and never compared head-to-head with these aggregates.

## 6. Artifacts

- `research/tool_evidence.json` — schema-validated structured assessment (13 tools, 14 sources, 6 capabilities)
- `research/tool_evidence.md` — this report
- `research/resource_check.txt` — timestamped nvidia-smi + free -h + df
- `research/sources/S1..S14` — hashed snapshots: task_001 adapter/service/manifest/recipe copies, LCAT run-config evidence, plugin module docs, 12-tool catalog snapshot, paper snapshots, qualitative-comparisons sidecar
