# Tool fit/readiness report — antibody-tool-scout-v2 (output 2 of 5)

Task: `task_007_huj3_gp120_fixed_framework_design` (huJ3 VHH fixed-framework CDR design vs HIV-1 C1086 gp120)
Run: `20261124_144106_4b9a2f` | Phase: research | Static verification only — no tool launches, GPU probes, installs or submissions.
Discovery sources: task-root files + conda env metadata files + local tool repositories (readable files only). Boltzmann/ToolUniverse connectors unavailable this session (`research/tool_catalog.json`: `unavailable_sources: [boltzmann, tooluniverse]`; 25-entry MAIN snapshot `research/tool_catalog.main_session.json` contains only agent/session tools, no scientific execution tools). Open-source local tools are therefore the only executable route; MAIN owns all execution.

Design masks (one-based, 121-aa parent): CDR1 26–33; CDR3 edit set {97, 101, 103–106}; protected 98–100 (S,T,Y); parent length retained; canonical backbone frozen on a sequence-matched parent model BEFORE design.

---

## (a) Fixed-backbone CDR redesign generators

### A1. AntiBMPNN (local) — RECOMMENDED PRIMARY, available-unverified→verified-for-inputs (static)

| Item | Evidence (artifact_observed unless noted) |
|---|---|
| Code | `/home/boltzmann10/agent_sci_boltpro_errors_tools/antibmpnn/Running_AntiBMPNN_run.py` (28,830 B; header: "adapted and edited from ProteinMPNN/protein_mpnn_run.py"), `protein_mpnn_utils.py` (63,491 B), `helper_scripts/{parse_multiple_chains,assign_fixed_chains,make_fixed_positions_dict,parsing_design_result}.py` |
| Weights | `/home/boltzmann10/agent_sci_boltpro_errors_tools/antibmpnn_model_weights/antibmpnn_{000,010,…,100}.pt`, 11 files ≈20 MB each. sha256: `antibmpnn_020.pt` = 3c1fbfae7d10654fcf536c1edd808291949d7721e6d358c150070e2a74b10b9b; `antibmpnn_000.pt` = 7c14574f83156585c28a014079adf48bb71addb57122db54b61a83b2492ddf2c. Script default path `../antibmpnn_model_weights` (relative to repo). |
| Envs | `abmpnn_gpu` (python 3.10.20, torch 2.5.1+cu121, numpy 2.2.6, biopython 1.87 — `conda-meta/` listing) is the MAIN-named env. Note: the repo's own `example/example_scripts.sh` begins `source activate mlfold`; current `mlfold` env (python 3.11.14, torch 2.10.0) also satisfies imports. No antibmpnn dist is pip-installed in any env — the runner is a standalone script importing `protein_mpnn_utils` from its own directory (works from repo cwd in any torch env). |
| Fixed-position capability | `--chain_id_jsonl` (designed vs fixed chains) + `--fixed_positions_jsonl` (fixed positions per chain) + `--pdb_path`/`--pdb_path_chains` for single-PDB mode (argparse block of `Running_AntiBMPNN_run.py`). `make_fixed_positions_dict.py --position_list "…" --specify_non_fixed` builds fixed = all-except-design-list. This exactly matches our masks: design-only {26–33} or {97,101,103–106}; every other residue (incl. protected 98–100) is fixed. Confirmed working pattern in `example/sample_test_huj3/` (huJ3-specific!). |
| VHH/nanobody support | YES, demonstrated for this exact target: `example/sample_test_huj3/` contains `fixed_pdbs.jsonl` (`{"HuJ3": {"B": [1..~130 fixed list]}}`), `assigned_pdbs.jsonl` (`{"HuJ3": [["B"], []]}`), `seqs/HuJ3|antibmpnn_000|N-0.0|T-0.1.fa`; input `inputs/HuJ3/HuJ3.pdb` (166,149 B, chain B only — single-domain format). Single-chain and complex inputs both supported (multi-chain parsing via `parse_multiple_chains.py`; prior env-docs runs used VHH/Ag and H/L/Ag complexes). |
| Exact documented command | From `example/example_scripts.sh`: `python ../helper_scripts/parse_multiple_chains.py --input_path <pdb_dir> --output_path parsed.jsonl`; `python ../helper_scripts/assign_fixed_chains.py --input_path parsed.jsonl --output_path assigned.jsonl --chain_list "B"`; `python ../helper_scripts/make_fixed_positions_dict.py --input_path parsed.jsonl --output_path fixed.jsonl --chain_list "B" --position_list "<design positions>" --specify_non_fixed`; `python Running_AntiBMPNN_run.py --jsonl_path parsed.jsonl --chain_id_jsonl assigned.jsonl --fixed_positions_jsonl fixed.jsonl --out_folder OUT --model_name antibmpnn_000 --num_seq_per_target 1000 --sampling_temp "0.1" --batch_size 10 --backbone_noise 0`; post-process `parsing_design_result.py --dir seqs/ --start <first> --end <last>`. |
| Platform contract (unavailable locally as a service) | `antibmpnn_service.py`/`main.py` wrap the same runner for the Boltzmann platform with frozen settings FIXED_MODEL_NAME=antibmpnn_020, T=0.1, backbone_noise=0.0, seed=37, DOMAIN_SCORE_CUTOFF=19.0. Prior platform runs exist (env-docs `src/task_013_.../inputs/execution_records/tool_details.json`, doc_ids 6afb34bb…, 6afb34cbd…). Not callable this session. |
| Readiness gaps | (1) Example huJ3 mask uses the ~130-residue 7RI1-chainB numbering (design 102–106); OUR masks are one-based on the 121-aa parent — fixed_pdbs must be regenerated from the sequence-matched parent model, not reused. (2) Sequence output is CDR-region FASTA/CSV; full-length candidates and framework-preservation checks need the documented post-processing. (3) abmpnn_gpu env lacks nothing required, but was never pip-checked at runtime here (static metadata only). |

### A2. ProteinMPNN (local) — AVAILABLE, setup detail: weights not co-located

| Item | Evidence |
|---|---|
| Code | `/home/boltzmann10/feb_work/ProteinMPNN/protein_mpnn_run.py` (30,468 B upstream CLI: `--fixed_positions_jsonl`, `--chain_id_jsonl`, `--pdb_path`, `--path_to_model_weights`, `--model_name`, `--sampling_temp`, `--num_seq_per_target`, tied positions, score_only) + full `helper_scripts/`. |
| Weights | `feb_work/ProteinMPNN/model_weights/` contains ONLY `abmpnn.pt` (20,042,525 B, sha256 fd41b40ee0f51974d73e1acb754cd8acaa36b3327543d5d28bcf4aa4e07b4a1b) — no vanilla v_48_0xx files. Vanilla ProteinMPNN weights exist on disk at `/home/boltzmann10/agent_sci_boltpro_errors_tools/thermompnn/vanilla_model_weights/v_48_{002,010,020,030}.pt` (6,681,301 B each) and `/home/boltzmann10/rfdiffusion_antibody_finetune/checkpoints/rfantibody/weights/ProteinMPNN_v48_noise_0.2.pt`; pass explicitly via `--path_to_model_weights`. `/home/boltzmann10/nagajyothi/ProteinMPNN` (referenced by `Dileep_boltpro/RFdiffusion3/run_proteinmpnn.sh`) is now MISSING. |
| Env | `proteinmpnn` (python 3.10.19, torch 2.9.1, numpy 1.26.4). No proteinmpnn dist installed — standalone-script usage like A1. CAVEAT: that env carries `__editable__.boltz-2.2.1.pth` → `/home/boltzmann10/nagajyothi/boltz/src`, which does not exist (broken editable; harmless unless `import boltz`). |
| Fitness | Same fixed-position semantics as A1; single-chain VHH or complex OK. Prior task_007 run used ProteinMPNN for the CDR3 scope (`results/task_007_… — Results.md`, source_reported). Same-objective alternative to A1 for both masks. |

### A3. IgDesign CDR mode — SETUP-REQUIRED (repo+weights present, env import broken, VHH format unverified)

| Item | Evidence |
|---|---|
| Repo | `/home/boltzmann10/agent_sci_boltpro_errors_tools/igdesign/` git main @ 70431eef0afaf0496d7d84e22dfdc1980ec9e70e; `src/igdesign/` complete (`model_wrapper.py`, `inference_utils.py`, `protein_mpnn.py`, `data/datasets/pdb_antibody.py`), README documents YAML-config inference (`python predict.py --config_name X.yaml`). |
| Checkpoints | `ckpts/igdesign_acvr2b_holdout.ckpt` (11,506,422,598 B ≈ 10.7 GiB) + `igmpnn_acvr2b_holdout.ckpt` (6,774,680 B); `download_ckpts.sh` present. |
| Env | `igdesign` conda env (python 3.11.18, torch 2.15.0, transformers 4.44.2, pytorch-lightning 2.0.9, ANARCI 2026.2.13.2, esm 3.2.1.post1/fair-esm 2.0.1, openfold dir, peptides 0.5.0). BUT `__editable__.igdesign-1.0.0.pth` points to `/home/boltzmann10/.sci/cache/scratch/tslp_igdesign/igdesign_repo` — DELETED (24h scratch pruning) → bare `import igdesign` FAILS in this env as-is. Working pattern on this host: sys.path wrapper inserting `<repo>/src` (env-docs `src/task_015_il36r_igdesign_cdr_redesign/run_001_.../code/run_igdesign.py`, which also documents the 24 GB-GPU fp16 adaptation and torch.load weights_only compat shim). |
| CDR masking | YAML `regions.<name>.positions` + `chain: heavy`, `region_order`, `condition_on_antigen`, epitope config (see `code/hcdr3_1shot.yaml`). Arbitrary one-based position lists → our CDR1/CDR3 masks expressible; framework and non-masked CDR residues are conditioned/fixed by design scope. |
| Compatibility gap (interpretation) | Dataset config requires a light-chain entry (`light: {chain: light_chain_id, has_sequence: True}`) and an antigen chain; IgDesign was trained on paired heavy/light Fabs. A light-chain-free VHH is not a documented input mode — adaptation would be an unvalidated change. Treat as conditional alternative for this VHH task, not a default node. |
| Resources | 11.5 GB checkpoint streamed to GPU (documented adaptation); ~21 GB RAM / 24 GB RTX 3090 proven sufficient for prior task_015/task_014 runs on this host (source_reported). |

---

## (b) Parent model building (sequence-matched huJ3 backbone before design)

| Route | Status | Evidence |
|---|---|---|
| **Boltz-2 monomer (struct-filter env)** | **AVAILABLE — documented route for exactly this step** | Prior task_007 run: "Predicted the huJ3 monomer with Boltz-2 and held its backbone fixed for sequence design" (`results/task_007_… — Results.md`, source_reported). Env + ckpts verified below in (d). |
| ESMFold | CODE PRESENT, TRUNK WEIGHTS ABSENT | `igdesign` env has `esm/esmfold/v1/` + `bin/esm-fold` (fair-esm 2.0.1 RECORD); `esm.pretrained.esmfold_v0()` loads `esmfold_3B_v0.pt` from `https://dl.fbaipublicfiles.com/fair-esm/models/…` (`esm/esmfold/v1/pretrained.py`). ESM2-3B PLM weights ARE cached (`~/.cache/huggingface/hub/models--facebook--esm2_t36_3B_UR50D`, 2 shards ≈11.3 GB) but the folding trunk checkpoint was NOT found on disk and `~/.cache/torch/hub` is absent → first use would require network. A prior env-docs run did execute "ESMFold v0 3B (local, fair-esm 2.0.1)" successfully (task_013 T11, venv path redacted) — weights existed somewhere then, not locatable now. |
| IgFold / ColabFold | ABSENT | No igfold/colabfold package in any inspected env or repo. |
| RFantibody | PRESENT BUT NOT FIT + env EMPTY | Repo/weights at `/home/boltzmann10/rfdiffusion_antibody_finetune/checkpoints/rfantibody/` (RF2_ab.pt, RFdiffusion_Ab.pt, ProteinMPNN_v48_noise_0.2.pt; pyproject rfantibody 1.0.0); conda env `rfantibody` contains ONLY pip/setuptools/wheel/packaging (12 site-packages entries) → not executable without setup. Scientifically it generates new heavy/backbone+CDR designs (paired H/L), not a fixed sequence-matched parent backbone → incompatible for this sub-goal. |
| ABodyBuilder3 | Editable install in igdesign env also points into the pruned `tslp_igdesign` scratch path (abodybuilder3-0.0.post1.dev21 .pth) → same broken-editable status as igdesign. |

Conclusion: Boltz-2 monomer prediction (single chain, no MSA) is the one verified-on-this-host route; ESMFold is a conditional alternative pending trunk-weight restoration (requires approval/network).

---

## (c) Descriptor calculation — peptides 0.5.0 (endpoint PD1/PD2/PD3)

| Item | Evidence (artifact_observed) |
|---|---|
| Presence | `igdesign` env: `peptides-0.5.0.dist-info` + `peptides/` (GPL-3.0, Martin Larralde). `mlfold` env: `peptides-0.5.0.dist-info` + `peptides/`. Both `peptides/__init__.py` byte-identical: sha256 c3680ec81c96e485f1d5fe6290ca6b62cbe378523feb9cbd3dc9d81a5a686375, 115,774 B. |
| PD1/PD2 API | `Peptide(seq).physical_descriptors()` → `PhysicalDescriptors(PD1, PD2, …)`; docstring: "PD1 is related to volume while PD2 is related to hydrophilicity". Backing table `peptides/tables/__init__.py::PHYSICAL_DESCRIPTORS` (`PD1: A −2.9, R 2.41 …`; `PD2: A −1.03 …`), aggregation = per-residue coefficient average. Python API only — RECORD shows no console entry points. |
| PD3 API | `Peptide(seq).charge(pH=7.4, pKscale="Lehninger")` → theoretical net charge (Henderson–Hasselbalch, Moore 1985); 9 pKa scales in `tables.PK` (Dawson, Solomon, Bjellqvist, Sillero, Lehninger, …) including `cTer`/`nTer` terminal groups. |
| Prior-run match | task_007 results/reference docs: "peptides==0.5.0 … PD1_volume, PD2_hydro, PD3_charge at pH 7.4" on CDR1 (26–33) and full CDR3 (94–110) segments, candidate-minus-parent Δ — exactly these endpoints. |
| Conditions to pin at execution | pKscale (default Lehninger) and terminal-group treatment were not explicitly recorded in the prior run's outputs; declare them (and the segment boundaries) before recomputation so parent/candidate values stay matched. No GPU/RAM concern (pure-Python table lookups). |

Exact usage: `/home/boltzmann10/anaconda3/envs/igdesign/bin/python -c "from peptides import Peptide; p=Peptide('GSIFNQYA'); pd=p.physical_descriptors(); print(pd[0], pd[1], p.charge(pH=7.4))"` (same for `…/envs/mlfold/bin/python`).

---

## (d) Optional structural scoring — Boltz-2 (struct-filter env)

| Item | Evidence |
|---|---|
| Version/route | `struct-filter` env: `boltz-2.2.1.dist-info` (METADATA: boltz 2.2.1, requires torch>=2.2, python <3.13; env python 3.10.19, torch 2.10.0). Console script `/home/boltzmann10/anaconda3/envs/struct-filter/bin/boltz` → `boltz.main:cli` (click). The `proteinmpnn` env's boltz is a broken editable (see A2) — use struct-filter for boltz. |
| Checkpoints (all present, `~/.boltz/`) | `boltz2_conf.ckpt` 2,286,561,469 B; `boltz2_aff.ckpt` 2,062,139,170 B; `boltz1_conf.ckpt` 3,595,352,714 B; `ccd.pkl` 345,859,128 B; `mols.tar` 1,855,662,080 B. |
| Entry command | `boltz predict <fasta_or_yaml> --out_dir <dir> --cache ~/.boltz [--checkpoint ~/.boltz/boltz2_conf.ckpt]`. Verified options in `boltz/main.py`: `--recycling_steps` (3), `--sampling_steps` (200), `--diffusion_samples` (1), `--step_scale`, `--max_parallel_samples`, `--use_msa_server` (off by default → single-sequence, appropriate here), `--write_full_pae`, `--seed`, `--output_format`, `--affinity_checkpoint`. Multi-chain YAML/FASTA input gives complex mode. |
| Expected outputs | Ranked structure models (`…_model_N.cif`; prior artifacts also carry .pdb conversions), `confidence_*.json` with ptm/iptm/plddt/complex confidence (computed in `boltz/model/modules/confidence{,_utils}.py` — iptm over cross-chain asym pairs), plus pae/plddt `.npz` when `--write_full_pae`. Matches prior task_007 artifacts (`HA_confidence_confidence_1_model_0.json`, `…_pae_…npz`, `…_plddt_…npz` naming in task_006 doc). |
| Caveats | (1) ipTM/pTM are Boltz-2 confidence endpoints — NOT comparable to the paper's AF3 `ranking_score` (reference.md evaluation rule). (2) Local `main.py` is patched with `run_with_optional_gpu_lock` honoring env `BOLTZ_GPU_LOCK` (fcntl lock file) — aligns with MAIN's `/home/boltzmann10/MONOCLONAL_SUBAGENT/shared_gpu_stage.lock` discipline; MAIN acquires locks at execution time. (3) A backup `main.py.bak_codex_20260615_gpu_lock_phase` documents the patch date. (4) 449-residue gp120 + 121-residue VHH complex proven feasible on this RTX 3090 in the prior run (complex ipTM/pTM values recorded). |

---

## Cross-check vs MAIN catalog snapshot

`research/tool_catalog.main_session.json` (25 tools) = agent/session tooling only; `research/tool_catalog.json` marks boltzmann+tooluniverse unavailable and confirms user policy overrides the default source order → open-source local execution is the sanctioned route. No Boltzmann plugin deferred tools were activated this session; any platform AntiBMPNN/Boltz-2 submission remains MAIN-owned.

## Selection summary (requirement → tool → readiness)

| Operation | Primary | Alternative | State |
|---|---|---|---|
| CDR1 26–33 redesign, fixed backbone | AntiBMPNN (A1) | ProteinMPNN (A2) | available-unverified (local, weights+docs+huJ3 precedent); needs regenerated masks on parent numbering |
| CDR3 {97,101,103–106} redesign, 98–100 protected | ProteinMPNN (A2) or AntiBMPNN (A1) — prior run split scopes this way | IgDesign CDR mode (A3) | A1/A2 as above; A3 setup-required + VHH format unverified |
| Parent sequence-matched model | Boltz-2 monomer (d) | ESMFold (trunk weights absent) | Boltz-2 verified-on-host (prior run); freeze output as canonical backbone |
| PD1/PD2/PD3 | peptides 0.5.0 (c) in igdesign OR mlfold env (identical bytes) | none needed | verified-for-inputs (API read from installed source) |
| Optional structure/confidence | Boltz-2 complex (d) | — | available-unverified; optional per assignment |

No scientific tool was launched; no GPU, env or service was probed; nothing was installed. All version claims above are `artifact_observed` from metadata/source files on disk except where marked `source_reported`.
