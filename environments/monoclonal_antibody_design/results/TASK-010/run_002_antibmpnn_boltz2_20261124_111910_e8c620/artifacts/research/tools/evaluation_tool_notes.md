# Evaluation/design tool readiness notes — task_010 (tool scout, research_001)

Read-only inspection, 2026-11-24. No model execution, install or submission performed.
Host observed state: RTX 3090 24 GB (24116 MiB free at check), RAM 21 Gi total /
~11 Gi available, swap 7.7/8.0 Gi used (RAM is the binding host constraint).

## 1. DiffAb (primary local generator) — verified-for-inputs (local)

- Repo: `/home/boltzmann10/Dileep_kumar/Rabies/design_setup/tool_repos/diffab`
  (github.com/luost26/diffab), HEAD `c3e2966601bf8025025ab87717b31b08fdd4834e`
  ("Update env.yaml", 2023-03-08), clean tree, 0 dirty entries.
- Env: conda `diffab` — Python 3.8.20, torch 1.12.1+cu11.3, `torch.cuda.is_available()=True`,
  biopython 1.78, numpy 1.24.4. Package importable from repo root only (`design_pdb.py`
  entrypoint; no site-packages install; `bin/` empty except .gitignore).
- Weights (`trained_models/`, sha256):
  - `codesign_multicdrs.pt` 61,402,139 B — `692113b6d48810933237a200be51ea5593d8715b25ee31291e194c5dd236ed06`
  - `codesign_single.pt` 61,402,139 B — `53d1c240020ce87c0d2a8f552accb41415106f1d26a8c8701076d76bde81a21e`
  - `fixbb.pt` 58,059,419 B — `484c6d85480155ae675e248441e476df4ca78d35b3ddd886f4aec238f22310e4`
  - `structure_pred.pt` 61,402,139 B — `171edb3ae67f31916ae260a3f3e3be78902a1ed1841af7b0155c91a44e27db11`
- Entrypoints: `design_pdb.py` (antigen-conditioned CDR redesign from complex PDB, `--heavy/--light`,
  config yaml in `configs/test/`), `design_dock.py`, `design_testset.py`.
- Resources (evidence): prior local run (task_002 run_004 sibling) generated 16
  codesign_multicdrs samples in **37 s GPU** at batch_size 8 on this host. Estimate: few GB VRAM
  (small ~4 M-param model), <4 GB RAM. Fits 24 GB GPU / ~10 GB free RAM with wide margin.
- Scheduler lesson (from task_002 `run_diffab.sh`): the ledger scheduler already holds
  `/home/boltzmann10/MONOCLONAL_SUBAGENT/shared_gpu_stage.lock` for heavy GPU stages; a stage
  script must NOT re-acquire it (documented prior double-acquire deadlock).

## 2. Boltz-2 v2.2.1 (local structure/interface scorer) — verified-for-inputs (local)

- Binary: `/home/boltzmann10/anaconda3/envs/struct-filter/bin/boltz`;
  dist-info `boltz-2.2.1` in that env's site-packages (METADATA Version: 2.2.1).
- Checkpoint: `/home/boltzmann10/.boltz/boltz2_conf.ckpt` 2,286,561,469 B, sha256
  `090e82ac8c92f5e943fa1b39e7410a44027bea7243c0bbb3caa67a77fc1428e1`;
  also present `boltz2_aff.ckpt` (2.06 GB), `boltz1_conf.ckpt`, `ccd.pkl`, `mols/`, `mols.tar`.
- Prior-use pattern (task_002 S04R driver): `boltz predict <yaml> --model boltz2
  --checkpoint ~/.boltz/boltz2_conf.ckpt --recycling_steps 3 --sampling_steps 200
  --diffusion_samples 1 --max_parallel_samples 1`, gated on **≥18 GiB free VRAM** before each
  launch; produced `confidence_*_model_0.json` (ipTM et al.), pldddt npz, full PAE/PDE.
  task_008/009 manifests show successful per-candidate Boltz2 outputs on scFv-scale complexes.
- Feasibility: antibody Fv/scFv + antigen-ectodomain complexes fit 24 GB VRAM one-at-a-time
  (single-sample settings above). Runtime per candidate grows with antigen size; no fresh
  timing measured in this read-only assignment.

## 3. IgDesign (local generator, memory-safe pattern) — available-unverified for this task

- Env: conda `igdesign` — Python 3.11.18, editable `igdesign-1.0.0`, `esm 3.2.1.post1`,
  `pytorch_lightning 2.0.9`, `transformers`, `anarci`, `abodybuilder3`, `accelerate`.
  **Editable .pth target is missing** (`/home/boltzmann10/.sci/cache/scratch/tslp_igdesign/…`
  pruned) → run with repo-root `sys.path` insertion as sibling scripts do.
- Repo: `/home/boltzmann10/agent_sci_boltpro_errors_tools/igdesign` (predict.py, main.py, ckpts/).
- Weights: `ckpts/igdesign_acvr2b_holdout.ckpt` 11,506,422,598 B, sha256
  `7aa8977851f6e184628a10b18417b5f53cd98be0b124c57745acc6b282c1a163`;
  `ckpts/igmpnn_acvr2b_holdout.ckpt` 6,774,680 B, sha256
  `5ead311d2d9da05ee412fef65cb448d09c1a6629b8c60f8cea80c2bc3177f5d6`.
- Memory-safe inference pattern (task_014 run_002 `run_igdesign_mmap.py`, reused in task_015):
  patch `torch.load` → `map_location='cuda:0'` (avoids materializing the 11.5 GB ckpt on CPU),
  build ESM base in fp16 `low_cpu_mem_usage=True`, `model.half()`, fp16 input batch.
  Documented peak: ~17.5 GB VRAM during load, CPU peak kept within ~10 GB free RAM.
  fp16 is the qualified memory-safe operating point (fp32-parity not established).
- Constraint fit: works on 24 GB GPU + ~10 GB free RAM only with the above pattern; plain
  `torch.load` of the ckpt would exhaust host RAM.

## 4. MEAN / RAAD (published CHIMERA-Bench comparators) — NOT locally executable

- No repos, weights, or envs found on this host (searches negative).
- CHIMERA-retrained weights not in the local chimera-bench snapshot (no `baselines/`).
- Upstream MEAN ships RAbD-trained paper checkpoints (source-reported); would require
  clone + env + weights download (installation outside scout scope).
- Published comparator values (mean±std, epitope-group H3, best-of-K) already available in the
  task benchmark `reference.md` and reproduced in the local `leaderboard.csv`.

## 5. Metric/evaluation tooling locally available

- `chimera_bench/metrics.py` (local snapshot, see companion snapshot note): AAR/CAAR
  (4.5 Å heavy-atom contact definition), Kabsch Cα RMSD, TM-score, Fnat, iRMSD, DockQ
  (8 Å Cα CAPRI-style definition), epitope precision/recall/F1, liability counts.
- BioPython 1.78 + numpy in the `diffab` env for PDB parsing/alignment (CPU, <1 GB RAM).
- No `dockq` pip package installed in any env; reuse `metrics.py::dockq_score` instead
  (matches CHIMERA protocol; avoids a new install).
- Boltz2 confidence outputs (ipTM/PAE) supply the structure-prediction-side evidence.

## 6. Same-objective local alternatives observed (readiness unqualified here)

conda envs indicating previously used local stack: `abmpnn_gpu` (AntiBMPNN), `proteinmpnn`,
`rfantibody`/`rfantibody_env` (RFantibody/RFdiffusion epitope-motif H3 design;
repo at `/home/boltzmann10/agent_sci_boltpro_errors_tools/rf_antibody/rfantibody`),
`protenix_fresh`, `seq-filter`, `abflow_benchmark`, `iggm_06abc563`, `AbMEGD`
(env present but no torch/repo found — likely broken), `rl_igfold`. Each requires MAIN
qualification before use; listed as conditional alternatives only.

## 7. Discovery order (no user preference stated)

Boltzmann (unavailable this session) → ToolUniverse (unavailable) → open source / local.
Preference order is discovery priority, not an accuracy ranking. Source snapshot:
`research/tool_catalog.json` (+ `tool_catalog.main_session.json`, 25-tool MAIN session
20261124_111910_e8c620 capture; dated metadata, not a health probe).
