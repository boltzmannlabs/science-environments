# Reviewed dossier reconstruction — task_002_pdl1_epitope_targeted_scfv_design

Attribution: coordinator consolidation of sa-0-b035db59 (review worker) tool-verified
findings, cross-checked against sa-0-7fcdff8b (antigen) and sa-1-705f2cf5 (tools)
outputs. Reconstructed by the workflow scientist (run sa-0-527a8e29) because the
review summary arrived truncated; every fact below was adjudicated by the coordinator
against on-disk sources before this note was written. Primary sources live in
`research/sources/`; this note is the reviewed-record reconstruction, not new research.

## 1. Starting framework (design scaffold)

- Source: Germinal repo, `pdbs/scfv.pdb`, archived at
  `research/sources/germinal_scfv_framework.pdb`.
- Identity: trastuzumab scFv, VH-linker-VL (vh_first = true), 242 residues total.
  - VH 120 aa:
    EVQLVESGGGLVQPGGSLRLSCAASGFNIKDTYIHWVRQAPGKGLEWVARIYPTNGYTRYADSVKGRFTISADTSKNTAYLQMNSLRAEDTAVYYCSRWGGDGFYAMDYWGQGTLVTVSS
  - Linker 15 aa (fixed): AGGGGSGGGGSGGGS
  - VL 107 aa:
    DIQMTQSPSSLSASVGDRVTITCRASQDVNTAVAWYQQKPGKAPKLLIYSASFLYSGVPSRFSGSRSGTDFTLTISSLQPEDFATYYCQQHYTTPPTFGQGTKVEIK
- Germinal CDR lengths (H1,H2,H3,L1,L2,L3) = [8, 8, 13, 6, 6, 9]. These lengths are
  the declared CDR edit boundaries for this task; framework is otherwise protected.

## 2. Target

- File: Germinal `pdl1.pdb` → `research/sources/germinal_pdl1_target.pdb`.
  PREDICTED model, no headers, pLDDT-like B-factors.
- Chain A, 115 res = A1 + mature PD-L1 2–115; sequence-identical to experimental
  35TL chain A (verified against `research/sources/rcsb_35TL_entry.json`).
- Chain B (118 res) is a VHH-like seed binder — NOT part of the design surface; it
  must not be treated as design input beyond what the Germinal yaml prescribes.
- Epitope/hotspots (germinal numbering): A37(I), A39(Y), A41(E), A96(R), A98(M);
  Chai-1 constraint residue A40(W).
- Glycosite N35 (UniProt) = A18 (germinal) lies 17–24 Å from the epitope; not
  occluding. An absent modeled glycan is not evidence of an accessible site.

## 3. H5 comparator (evaluation only — coordinates FORBIDDEN as design input)

- Experimental 35TL: 3.93 Å, chains A = PD-L1, B = VH+CH1, C = VL+CL; EMD-77181 real
  (verified in `research/sources/emd77181.json`).
- H5 sequences: `/home/boltzmann10/shared_metric_tools/prepared/task002_h5_pdl1.fasta`
  (frameworks trastuzumab-compatible, CDRs redesigned).
- 35TL coordinates are evaluation-only. Any use as generation input is a violation.

## 4. Prior executed evidence (REUSE; do not regenerate)

- Local Boltz2 H5+PD-L1 prediction + Kabsch-on-PD-L1 RMSD:
  `/home/boltzmann10/shared_metric_tools/results/task002_h5_rmsd.json`
  — H5 antibody CA RMSD 14.942 Å executed vs 1.25 Å published (different predictor);
  ipTM 0.9262, complex_pLDDT 0.9549.
- Raw artifacts: `/home/boltzmann10/shared_metric_tools/results/task002_boltz2_local/`.
- Shared metric library: `/home/boltzmann10/shared_metric_tools/metrics.py`
  (rmsd/tm/lddt) + `id35tl.py` (task002 CDR-identity tooling).

## 5. Local tool inventory (scout-verified on disk)

- AntiBMPNN weights: `feb_work/ProteinMPNN/model_weights/abmpnn.pt` (20 MB,
  sha256 fd41b40e…) and
  `agent_sci_boltpro_errors_tools/antibmpnn/antibmpnn_model_weights/antibmpnn_030.pt`.
- Conda envs: `abmpnn_gpu` (torch 2.5.1+cu121) and `proteinmpnn` EXIST;
  `pxdesign` DOES NOT EXIST.
- IgDesign ckpt (11.5 GB acvr2b_holdout) exists but env source pruned → import
  broken; treat IgDesign as unavailable without repair.
- Protenix: `/home/boltzmann10/Protenix_fresh_official` (germinal yaml references
  conda env `protenix`); env existence must be re-checked before use.
- Local Boltz2 CLI: prior successful runs (evidence: `results/task002_boltz2_local/`).
- GPU RTX 3090 24 GB (~24116 MiB free at scout time); RAM ~11 GB available.
- ToolUniverse 1.5.7 venv OK:
  `/home/boltzmann10/.sci/environments/science-tooluniverse/gen-812c282f59a14dcc8dfe6948f9aed76c/venv`
  (847 tools; PDBe/RCSB/AlphaFold REST tools).
- Boltzmann plugin skill contracts exist (protein-target-aware-antibody,
  protein-antibody-generation, protein-structure-prediction modules readable);
  actual `boltzmann_submit` availability in the analyst's context must be checked
  at execution time.

## 6. Objective and declared constraints (frozen BEFORE design)

- Objective: framework-conditioned, epitope-targeted scFv design vs human PD-L1
  epitope {I37, Y39, E41, R96, M98 (germinal numbering); W40 constraint}.
- Constraints declared before design: CDR edit boundaries per Germinal lengths
  [8,8,13,6,6,9]; framework otherwise protected; VH-linker-VL order; linker
  AGGGGSGGGGSGGGS fixed.
- Evaluation endpoints: paired-domain integrity; ipTM / interface PAE / per-chain
  pLDDT; epitope contacts / buried area / H-bonds / clashes; CA RMSD (H5
  reconstruction separate); novelty & liabilities (CDR identity vs H5 + database
  scope, IS, liabilities).
- Published benchmarks (separate from executed): H5 RMSD 1.25 Å; 470 passing /
  48 validated; CDR identity ~40 % / < 52 %; IS ≤ 0.2.

## 7. Unresolved questions carried into planning

- Protenix conda env existence (check `conda env list` at execution).
- Boltzmann plugin submit-tool availability in the executing analyst context.
- Chain B handling in generation inputs: Germinal yaml is authoritative
  (`research/sources/germinal_scfv_pdl1.yaml`); cropping/chain-B removal requires a
  reversible residue map per antigen-context-review rules.
