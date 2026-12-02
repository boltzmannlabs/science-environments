# Prospective execution-compatibility note (recorded BEFORE full-panel launches)

At 2026-11-29T11:38Z, bounded 4-row pilots of all three frozen scorers completed
successfully on the exact task panel rows (WT + 3 mutants):

- ProteinMPNN dual-chain wrapper: conda env `proteinmpnn`, pinned wrapper
  `get_model_log_likelihood_sequential_onGPU.py --name 5a12_ang2 --gpu 0 --seed 42`,
  output column `log-likelihood`, 4/4 finite scores.
- ESM-IF1: conda env `ppiflow` (torch 2.3 + torch_scatter), task launcher
  `legacy_ckpt_launcher.py` wrapping the pinned `get_model_log_likelihood.py`,
  verified checkpoint sha256 be4ba36e..., 4/4 finite scores.
- AntiFold: same env/launcher, verified checkpoint sha256 d5c442fa..., 4/4 finite.

Compatibility shims in `legacy_ckpt_launcher.py` (NO model or scoring change):
1. `torch.load(..., weights_only=False)` after verifying the checkpoint SHA-256,
   required because PyTorch >=2.6 changed the default and the official Meta /
   AntiFold checkpoints contain an `argparse.Namespace` config.
2. Alias `biotite.structure.filter_backbone = filter_peptide_backbone` for
   biotite >=1.0; this is the same backbone-atom filter under its new name.

These shims were needed only to execute the pinned scorers in the available
environments. Frozen score definitions, direction (higher=stronger), weights,
chain order H,L,A, eligibility and top-20 rule are UNCHANGED from
`scoring_protocol_FROZEN.json` (frozen 2026-11-29T11:29Z). No label was read by
any pilot; pilot outputs contain only sequences and scores.

Pilot runtime: ProteinMPNN ~4.5 s/row; ESM-IF1 and AntiFold one forward per row.
Full panel = 944 rows per method. GPU jobs are serialized under the campaign
shared lock, one at a time, with 2 GiB headroom.
