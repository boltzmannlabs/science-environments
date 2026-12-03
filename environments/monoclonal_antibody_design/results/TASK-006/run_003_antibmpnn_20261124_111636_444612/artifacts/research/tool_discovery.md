# Tool Discovery & Selection — task_006_vhh_ha_rsv_fixed_framework_design

**Worker:** antibody-tool-scout-v2 (leaf research worker, MAIN bridge session 20261124_111636_444612)
**Run:** research_20261124_bridge · **Phase:** research · **Date:** 2026-11-24 · **Scientific execution performed:** none (discovery/metadata only)

---

## 0. Catalog and environment evidence basis

| Source | State | Evidence |
| --- | --- | --- |
| Exported MAIN catalog (aggregator) | 2 sidecars, default order boltzmann → tooluniverse → open_source; `unavailable_sources: ["boltzmann"]` | `research/tool_catalog.json` (sha256 recorded in file; checked_at 2026-11-24T11:31:04Z) |
| MAIN session snapshot | 25 tools, **zero scientific connectors**: browser_*, vault_*, clarify, delegate_task, execute_code, memory, patch, read_file, search_files, skill_manage, skill_view, skills_list, terminal, text_to_speech, vision_analyze, web_extract, web_search, write_file, tool_search, tool_describe, tool_call | `research/tool_catalog.main_session.json` |
| Boltzmann deferred connectors | boltzmann_submit / status / upload / download / fetch_tool_log present as **deferred connector wrappers only**; no `job_name` contract, module or scientific payload schema is installed in this profile (`skill_view(boltzmann:tools)` → "not selected for the specialist"; no contracts file readable). A wrapper without an installed contract cannot carry a validated scientific job. | tool_search/tool_describe output, 2026-11-24 |
| ToolUniverse | **0 entries** — installed metadata only; no tools, no source files, execution/credentials unverified | `research/tool_catalog.tooluniverse.json` |
| Local env (observed 2026-11-24) | biopython **1.88** in conda base (ShrakeRupley SASA, SVDSuperimposer, NeighborSearch import-verified) — note: MAIN briefing said 1.84; 1.88 is what runs now. boltz **2.2.1** + prodigy-prot **2.2.4** + freesasa in env `struct-filter`. BioPhi **1.0.11** + ANARCI 2026.2.13.2 in env `rl_biophi` (import-verified from its source tree). DiffAb repo clone at commit `c3e2966` (2023-03-08, no tags; upstream luost26/diffab) with 4 model `.pt` files; env `diffab` has torch 2.14.1+cu130 (package itself not pip-installed — run from repo root). Aggrescan3D standalone under env `aggrescan3d_py27` (Python 2.7.15). GPU: RTX 3090 24 GB (24576 MiB), CUDA 13.0 driver. **No Rosetta/PyRosetta anywhere** (5 envs probed + PATH). **No OASis database on disk** (system-wide filename search; prior task-001 run log shows `biophi oasis` failing with `Missing option '--oasis-db'`). | terminal probes 2026-11-24 |

**User policy application (Boltzmann → ToolUniverse → open source, preference not ranking):** Boltzmann is unusable for science in this profile today (no installed contracts → flag, not silently skipped); ToolUniverse has 0 entries (gap); therefore every stage resolves to **local open source**, with exact repos/versions below. This is a coverage conclusion, not an accuracy ranking.

---

## 1. Stage 1 — Input preparation (scaffold extraction, complex construction, numbering maps)

| Candidate | Route / exact name | Access state | Fit |
| --- | --- | --- | --- |
| **Biopython 1.88 (conda base)** — SELECTED | local conda run, `Bio.PDB`, `Bio.SVDSuperposer`... (`SVDSuperimposer`), `Bio.PDB.SASA.ShrakeRupley`, `Bio.Align.PairwiseAligner` | verified-for-inputs (imports OK, 2026-11-24) | Extract 3EAK chain A residues 1–127, drop duplicate chains/tags; author-numbering verification for 5VLI B521/B545/B552 and 7LUC A305/B456 (MAIN already hash-verified the native inputs under `inputs_native/`); parent-position → CDR-region map for one-based 26–35 / 55–60 / 102–117 |
| ANARCI 2026.2.13.2 (env `rl_biophi`) | local conda run | verified-for-inputs | Optional numbering (Chothia/IMGT/Kabat) to cross-map task one-based regions; scaffold is camelid VHH so heavy-chain scheme applies |
| pdb-tools / PDBFixer | open source (pip) | setup-required, not installed | Only needed if protonation/chain-rename tooling beyond Biopython is wanted |

**MAIN action:** local python in conda base; no Boltzmann job exists for this stage.
**Alternative (same objective):** ANARCI-based extraction script in `rl_biophi` if scheme-aware numbering is required.

## 2. Stage 2 — Constrained fixed-framework CDR generation (CDR1 26–35, CDR2 55–60, CDR3 102–117; lengths 7/6/5–13)

| Candidate | Route | Access state | Fit |
| --- | --- | --- | --- |
| **DiffAb @ c3e2966 (repo + env `diffab`)** — SELECTED | local: run `design_pdb.py` from repo root under env `diffab` (torch 2.14.1+cu130; 4 model .pt present) | verified-for-inputs (repo/env/GPU verified; model not executed by scout) | `codesign_single`/`codesign_multicdrs` sample CDR sequence+structure conditioned on antigen context; framework outside masked CDRs is held as context. GPU: fits 24 GB easily for a VHH+antigen-epitope crop. **Prerequisite:** DiffAb requires a bound antibody–antigen complex pose; no antibody is bound in 5VLI/7LUC, so a pose must be constructed first (repo's HDOCK route is not configured locally; pose construction = stage-1/2 planning item for MAIN). Editable-region enforcement is by input construction (mask exactly the task CDR spans) + stage-3 post-filter, since DiffAb detects CDRs with its own numbering (`find_cdrs`). Loop-length variation (CDR3 5–13) is supported by the diffusion sampler |
| ProteinMPNN (repo `/home/boltzmann10/feb_work/ProteinMPNN`, env `proteinmpnn`) | local run | verified-for-inputs (env imports OK) | Fixed-backbone CDR sequence design with per-position constraints — exact editable-region control, but no new loop conformations (CDR3 length changes need a backbone per length, e.g. from DiffAb). Use as sequence-redesign/alternative arm |
| RFdiffusion + ProteinMPNN + fine-tuned RF2 (the published reference stack) | open source | unavailable locally (`rfantibody` env has no importable packages) | Literature/published-method reference only; not an executable node here |

**MAIN action:** local GPU run under the shared exclusive GPU lock. **Boltzmann: no coverage.**

## 3. Stage 3 — Structural validity (incl. framework backbone 0.5 Å tolerance)

| Candidate | Route | Access state | Fit |
| --- | --- | --- | --- |
| **Biopython SVDSuperimposer (conda base)** — SELECTED | local | verified-for-inputs | Internal framework-backbone RMSD vs parent after superposition on framework Cα (whole-body rigid motion cancels; tolerance 0.5 Å declared pre-evaluation). Also sequence-correspondence/edit-trace checks vs allowed regions |
| **Boltz2 2.2.1 (env `struct-filter`)** — SELECTED (complex confidence/geometry leg) | local CLI in `struct-filter`; the Boltz2 checkpoint in conda env struct-filter is referenced **without writing its path** (per >256 MiB rule) | verified-for-inputs (package + checkpoint existence per MAIN; not executed by scout) | Design-consistency check of generated complexes: pAE / ipTM / predicted structure vs input. RTX 3090 24 GB sufficient for VHH + HA/RSF crops (~170–500 residues) |
| DockQ (wallnerlab) | open source | setup-required | Only if docking-accuracy vs a reference geometry were needed; no native reference complex exists here |

**Boltzmann: no coverage.** MAIN action: local runs; GPU leg serialized on the shared GPU lock.

## 4. Stage 4 — Aggregation propensity

Benchmark analyst families: **SAP** (published) vs **exposure-filtered KD hydrophobicity** (workflow).

| Candidate | Route | Access state | Fit |
| --- | --- | --- | --- |
| **Aggrescan3D 2.0 standalone (env `aggrescan3d_py27`, Python 2.7.15; local source copy with upstream runner scripts)** — SELECTED (SAP family) | local py2.7 CLI, CPU | verified-for-inputs (interpreter verified; not executed by scout) | Structure-based spatial aggregation propensity with per-residue contributions — closest local executable to the SAP family (projects Aggrescan scale onto structure; its own scale, not Chennamsetty-SAP units). CPU-only; run under RAM lock |
| **Biopython Shrake–Rupley + Kyte–Doolittle filter (conda base)** — SELECTED (workflow family) | local python | verified-for-inputs | Reproduces the reference.md workflow definition exactly (mean KD over residues with relative exposure >0.3; native scale −1.242 benchmark) |
| TAP (SAbPred web) | web | unavailable-infra (no API/local install) | Conditional alternative only; web form usage conflicts with local-first execution |

Note: A3D and exposure-filtered KD are **not numerically interchangeable**; report both under separate definitions (matches benchmark boundary: "retain the separate scales without assigning a cross-method pass cutoff").

## 5. Stage 5 — Humanness

Benchmark analyst families: **OASis 9-mer prevalence (≥10% subjects)** vs **whole-VHH 9-mer reference matching**.

| Candidate | Route | Access state | Fit |
| --- | --- | --- | --- |
| **BioPhi 1.0.11 OASis (env `rl_biophi`)** — SELECTED but BLOCKED | local CLI `biophi oasis --oasis-db … --min-percent-subjects 10` | verified-for-inputs (package import-verified) **minus database**: no OASis SQLite db on disk (system search 2026-11-24; prior task-001 receipt shows the exact `Missing option '--oasis-db'` failure) | Reference-family humanness (per-chain donor pools, ≥10% subjects). Needs OASis_9mers_v1.db (Zenodo 5164685, 6.5 GB gz / 21.5 GiB expanded — also a RAM/disk consideration under the shared RAM lock) |
| Whole-VHH 9-mer matching vs human IG reference (Biopython/base) | local | setup-required | Workflow family (reference.md: 62/113 fraction scale). Requires a human-immunoglobulin reference FASTA/collection — none found locally; must be built/provisioned |
| promb 1.0.2 (pip; MIT) | open source | setup-required (not installed) | Ships precomputed OASis ~10% 9-mer set (5,725,303 9-mers); documented as a close proxy, not identical to BioPhi OASis (pooled donors, strict `>` cutoff vs per-chain `>=`) — acceptable approximation family if the full db is not procured |

**MAIN action (decision):** procure OASis db (download + md5 28fa18135b3ef1710970f72b5953cbc5) → BioPhi route; or build a human IG reference collection → 9-mer-fraction route; or approve `pip install promb` approximation. **Boltzmann: no coverage.**

## 6. Stage 6 — Interface interaction energy

Benchmark analyst families: **Rosetta ddG FastRelax** (published) vs **PRODIGY kcal/mol** (workflow).

| Candidate | Route | Access state | Fit |
| --- | --- | --- | --- |
| **PRODIGY / prodigy-prot 2.2.4 (env `struct-filter`, freesasa present)** — SELECTED | local CLI `prodigy -q -np N <pdb>` (CPU; `--selection` for partner definition) | verified-for-inputs (dist-info verified; not executed by scout) | Contact-based ΔG prediction in kcal/mol on prepared complexes; batch mode for panels; identical protocol across HA/RSV enables matched comparisons. **Different definition from Rosetta ddG** — not numerically interchangeable (reference.md boundary respected) |
| Rosetta FastRelax + ddG | open source (RosettaCommons) | **unavailable** — no rosetta CLI on PATH, no PyRosetta in any probed env | The published definition cannot be executed locally today; would need license download + install (MAIN/user decision). Reported as unfilled reference-metric capability |
| Boltz2 pAE/ipTM | local (`struct-filter`) | verified-for-inputs | Interface confidence, complements energy but is not an energy — keep as separate endpoint |
| GearBind (env `gearbind`, esm+torch; prior validated local runs in the APRIL pipeline tree) / DeepRankAB (env `deeprank-ab`) | local | available-unverified for this task | Same-objective alternatives for affinity-type scoring; pipeline scripts and prior single-structure validations exist under APRIL_EXPERIMENTATION; would need task-scoped qualification by MAIN |

**Boltzmann: no coverage.**

## 7. Stage 7 — Predicted cross-target specificity (HA↔RSV panel, both directions)

Benchmark analyst family: **normalized pAE-positive fraction** (published: RF2 pAE <10 Å, decoy positives normalized to intended-target positives; zero denominator → undefined).

| Candidate | Route | Access state | Fit |
| --- | --- | --- | --- |
| **Boltz2 2.2.1 per-target pAE/ipTM (env `struct-filter`)** — SELECTED | local GPU CLI, serialized on shared GPU lock | verified-for-inputs | For each candidate × {intended target, cross-target decoy}: predict the complex, extract cross-chain pAE; positive = pAE <10 Å under a declared averaging (workflow precedent: symmetric mean over both cross-chain PAE blocks, 6.895 Å scale); normalize decoy positive fractions to the intended-target positive fraction. Boltz2 pAE is the local **analog** of the published RF2 pAE — same family, different predictor; keep predictor identity in every row |
| **PRODIGY energy contrast** (env `struct-filter`) | local CPU | verified-for-inputs | Second axis: ΔG(decoy) − ΔG(target) per candidate (workflow precedent +1.4 kcal/mol HA-vs-RSV contrast). Supports the minimum panel (HA cand vs RSV F; RSV cand vs HA) and any added native decoys |
| DiffAb-fixed pose rescore | local | conditional | Only if poses are reused rather than re-predicted |

**Boltzmann: no coverage.**

---

## Resource fit and scheduling (RTX 3090 24 GB; shared exclusive locks)

- GPU stages: DiffAb sampling (stage 2) and all Boltz2 predictions (stages 3/7). Both fit in 24 GB for VHH+antigen crops. They **must serialize** through `/home/boltzmann10/MONOCLONAL_SUBAGENT/shared_gpu_stage.lock` (shared with sibling tasks 7–12); plan one GPU tenant at a time.
- CPU stages: Biopython prep/validity, Aggrescan3D, PRODIGY, BioPhi — run under `shared_ram_stage.lock`; note the expanded OASis db (~21.5 GiB) would be a major RAM/disk consumer if procured.
- Boltz2 checkpoint (>256 MiB) is referenced only as "the Boltz2 checkpoint in conda env struct-filter"; its path is intentionally absent from this document.

## Gaps, blockers, and MAIN decisions

1. **Boltzmann catalog gap (all stages):** wrappers exist, no installed scientific contracts → Boltzmann-first policy cannot be exercised. If remote Boltzmann execution is wanted, the user must authorize the profile via `/add_boltzmann`; otherwise proceed local-only (recommended given verified local assets).
2. **ToolUniverse gap:** 0 entries — nothing to select from at preference rank 2.
3. **OASis database absent (stage 5):** BioPhi blocked; decision: download db vs build 9-mer reference collection vs promb approximation.
4. **No Rosetta (stage 6):** published ddG definition non-executable locally; PRODIGY selected as the same-family executable; ratification needed from MAIN/benchmark analyst (definitional boundary already documented).
5. **DiffAb pose prerequisite (stage 2):** bound-complex pose must be constructed before conditioning (HDOCK route unconfigured; epitope-guided placement to be defined by MAIN during execution planning).
6. **Biopython version drift:** briefing said 1.84; live env is 1.88 — record 1.88 as the executed version when the time comes.

## Sources

- Exported catalog: `research/tool_catalog.json`, `research/tool_catalog.main_session.json`, `research/tool_catalog.tooluniverse.json` (task root)
- Task/benchmark: task_006 definition md; benchmark `reference.md` (workflow metric precedents: KD-filtered surface score, 9-mer fraction, PRODIGY, Boltz2 pAE/ipTM); `ENVIRONMENT_SPEC.md`
- Local probes: conda env/interpreter/import checks, filesystem searches, git metadata (DiffAb c3e2966), task-001 OASis failure receipt — all 2026-11-24, read-only
- Open-source primaries: github.com/luost26/diffab (modes/runner docs); Zenodo record 5164685 (OASis_9mers_v1.db, md5 28fa18135b3ef1710970f72b5953cbc5); BioPhi server + heurekaskills BioPhi usage notes (no server API; CLI options; promb 10% proxy deviation); github.com/haddocking/prodigy + PRODIGY method page (IC/NIS linear model, RMSE 1.89 kcal/mol); Aggrescan3D 2.0 (NAR, PMC6602499)

*No candidate tool was invoked; no jobs, pilots, uploads, installs or downloads were performed.*
