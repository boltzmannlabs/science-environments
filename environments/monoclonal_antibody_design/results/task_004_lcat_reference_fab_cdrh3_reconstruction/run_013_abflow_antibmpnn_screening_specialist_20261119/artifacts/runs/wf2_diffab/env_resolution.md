# wf2 DiffAb environment resolution — task_004 (5BV7 CDR-H3 reconstruction)

**Date:** 2026-11-19 UTC. **Node:** wf2_n2 (env/checkpoint preflight).

## Resolution: torch 1.12.1+cu113 runs natively on this RTX 3090 (sm_86). No remedy needed.

### Concrete evidence (live commands, this session)

Env binary used directly: `/home/boltzmann10/anaconda3/envs/diffab/bin/python`
(note: `conda run -n diffab` is broken in this shell — conda 24.11.3 activation
raises `TypeError: expected str, bytes or os.PathLike object, not NoneType` in
`conda/cli/activate.py _get_deactivate_scripts`; env binaries invoked by absolute
path instead).

- Python 3.8.20 (conda-forge), torch 1.12.1, cuda 11.3 wheel.
- `torch.cuda.get_arch_list()` → `['sm_37','sm_50','sm_60','sm_61','sm_70','sm_75','sm_80','sm_86','compute_37']` — **sm_86 kernels are included in the wheel** (cu113 builds ship sm_86).
- `torch.cuda.is_available()` → True; device = NVIDIA GeForce RTX 3090, capability (8, 6).
- Trivial CUDA op: `x = torch.randn(1024,1024,device='cuda'); y = x@x; synchronize` → matmul_ok_sum: -4523.078125, exit 0. **No sm_86 kernel error, no "no kernel image available".**
- `torch.cuda.is_bf16_supported()` → True (Ampere). DiffAb upstream does not use bf16 autocast by default; sampling runs fp32 — 24GB VRAM is ample for one Fab+antigen graph, batch 1.
- Driver: NVIDIA-SI 580.159.03, CUDA Version 13.0 (driver-side; forward-compatible with the cu113 runtime).

### FORBIDDEN remedies NOT used
- No `TORCH_CUDA_ARCH_LIST="8.6"` reinstall (not needed — wheel already has sm_86).
- No alternate env, no CPU fallback, no new installs.

### Checkpoints (verified sha256, this session)
Root: `/home/boltzmann10/platform_tools/models/diffab/` (mirror at `platform_tools/diffab/models/diffab/`, byte-identical per manifest):
- `codesign_single.pt` 61402139 B `53d1c240020ce87c0d2a8f552accb41415106f1d26a8a8701076d76bde81a21e`
- `codesign_multicdrs.pt` 61402139 B `692113b6d48810933237a200be51ea5593d8715b25ee31291e194c5dd236ed06`
- `fixbb.pt` 58059419 B `484c6d85480155ae675e248441e476df4ca78d35b3ddd886f4aec238f22310e4`
- `structure_pred.pt` 61402139 B `171edb3ae67f31916ae260a3f3e3be78902a1ed1841af7b0155c91a44e27db11`

All match `models/diffab/manifest.json` (repo luost26/DiffAb @ a64a21d35ff433e8f7ee0205726f07443847a2c0).
`torch.load(codesign_single.pt, map_location='cpu')` OK (keys: config/model/optimizer/scheduler/iteration/avg_val_loss).
ANARCI importable in env (`diffab/lib/python3.8/site-packages/anarci`) — used by upstream `renumber` step (Chothia).

### Execution route
Upstream CLI: `/home/boltzmann10/platform_tools/diffab/upstream/design_pdb.py`
`python design_pdb.py <pdb> --heavy C --light B -c <cfg> -o <out> -b 1 -s <seed>`
- Wrapper `main.py`/TOOL_INPUT_REFERENCE.md documented (config `codesign_single`, `cdrs: [H_CDR3]`, batch_size, seed); wrapper targets storage-backed job plumbing — for this local lane the upstream CLI is invoked directly with equivalent parameters (config copied to `config_h3only.yml`, num_samples 16, H_CDR3 only, explicit heavy C / light B).
- DiffAb is in-context: conditions on full pose backbone incl. native H3 backbone — inherent scientific design, allowed for GENERATION. Native H3 sequence/coords never recorded by this lane (RemoveNative masks them pre-sampling; upstream `reference.rdb`/`REF1.pdb` outputs are Chothia-renumbered inputs — kept but the native H3 sequence is not transcribed anywhere in lane artifacts).

## Verdict: GO
