# Frozen stage manifest — run_001_subagent_20261128T051639Z

Task: task_017_tnfrsf9_igdesign_cdr_redesign (Utomilumab / TNFRSF9).
Frozen BEFORE generation and reference scoring. YOLO policy defaults recorded 2026-11-28:
use local IgDesign (proven prior run, exact source commit) for masked native reconstruction;
use an own-protocol AF2-multimer structural track labelled NON-COMPARABLE to released
predictor values. Warnings: only cached checkpoint is named `acvr2b_holdout` (generality
not documented by checkpoint metadata); matched ABB2/ABB3/ABB3-LM/ESMFold reproduction
is unavailable; released values stay source-reported context only.

## Identity and inputs (hash-verified 2026-11-28)
- task md e4d776bbcb568415e4bea1a441844a2a72ec5877b0181d4a89a31c222ba6994c
- benchmark reference.md 8318381da6e02e5fa968ea431d89910f3e209f5582bf0dba8977b3eb620ccc7f
- ENVIRONMENT_SPEC.md 13ab42a290732b930361ca5f7c6ab67a81b24a43bb62c10a9130d7d69a4c6e47
- Utomilumab-TNFRSF9.csv 5b805d1ee43902b4f0a8520085fb1c2921776f4d8620b70ff046789b4525619c
- 6MI2 PDB 13bfd67747ff4e9e2fe978c72218b8bc59b06979a7189f5464962450fa847530
- IgDesign repo git HEAD 70431eef0afaf0496d7d84e22dfdc1980ec9e70e (exact required revision)
- runner code/run_igdesign_mmap.py 54adb4432aaec335e37c87335ce7ee46195a5ba33406cb9394eff8e1c1693831

## Declared edit scopes (kept separate, never pooled)
- hcdr3_only: VH 0-based positions 96..104 (native ARGYGIFDY). HCDR1/HCDR2 native.
- hcdr123: HCDR1 25..32 (GYSFSTYW), HCDR2 50..57 (IYPGDSYT), HCDR3 96..104.
- Variable-domain indexing: 0-based within the IMGT fwr1..fwr4 truncated VH (116 aa)
  as consumed by IgDesign PdbAntibodyDataset; NOT full PDB author numbering.
- Protected: entire VL (lambda, chain B, 109 aa var domain), all VH framework outside
  the declared mask, native loop lengths. IgDesign condition_on_light_chain=true,
  condition_on_antigen=true, predict_light_chain=false preserve pairing/conditioning.
- Complex: 6MI2 A=VH, B=lambda VL, C=antigen (canonical); D/E/F are separate ASU copies
  and are not mixed into any evaluation.

## Sampling budget and seeds (frozen before generation)
- Per scope: 10 decoding orders x 10 PMNN sequences x 1 LM sample = 100 samples
  (matches the released best-of-100 budget).
- random_seed = 0; pmnn temperature 0.5; output/LM temperature 0.5;
  independent_loss=true; epitope_idxs_or_all=all; batch_size=1; num_batches=1.
- 1-shot AAR = sample index 0 (declared in advance, NOT drawn from the best-of-100 pool
  as a post-hoc choice); best-of-100 = max over the same 100 samples, reported separately.
- fp16 inference is the memory-safe operating point on this 24 GB GPU; documented, not
  asserted equivalent to fp32.

## Evaluation settings (frozen before scoring)
- AAR(CDR) = matched editable positions / editable positions; per CDR and length-weighted
  joint HCDR123; native editable sequence retained in evaluator; mean/max/n/n_full_recovery.
- Structural: AF2-Multimer (ColabFold alphafold2_multimer_v3, 5 models, no templates,
  rank_001) folded antigen-free paired VH+VL Fv; reference control folded identically.
- Atoms: C-alpha only. Regions: HCDR1/2/3 (0-based 25..32/50..57/96..104 in VH var
  domain), union HCDR123, full Fv (VH 116 + VL 109 = 225).
- Alignment: one Kabsch superposition on Fv framework CA (all Fv residues except the
  three VH CDRs), applied to the full coordinate array before regional RMSD.
- Sequence identity assertion: predicted VH must equal the designed VH exactly; failed
  folds are reported, never silently dropped.
- Units Angstrom, lower better. Released ABB2/ABB3/ABB3-LM/ESMFold rows are
  source-reported positive controls (context only), never pooled or used as candidate
  thresholds. Native self-comparison 0.0000 A is a sanity check only.

## Prospective ranking rule (frozen)
Eligible = zero off-mask edits, VL and protected VH unchanged, loop lengths retained,
unique CDR triple. Rank within scope by IgDesign independent cross-entropy (lower =
more confident under the fixed backbone), with structural HCDR3/Fv scRMSD reported as
descriptive own-protocol context; no affinity claim. Retrospective oracle kept separate.

## Resource policy
RTX 3090 (24 GB), ~15 GiB RAM available at freeze, GPU compute 0%, shared cooperative
GPU/RAM locks in /home/boltzmann10/MONOCLONAL_SUBAGENT with 2 GiB reserve. Defer heavy
GPU work at >=90% compute or inadequate capacity; never stop unrelated processes or
clear swap. Peak IgDesign load ~17.5 GB VRAM.
