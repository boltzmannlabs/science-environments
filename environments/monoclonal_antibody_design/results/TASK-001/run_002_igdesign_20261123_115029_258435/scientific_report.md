# HER2 / trastuzumab — igdesign co-design workflow results

Run: `run_002_igdesign_20261123_115029_258435` (task_001_her2_trastuzumab_interaction_optimization, workflow wf-a-igdesign-codesign).

## Objective and design hypothesis

Reference-guided interaction optimization of trastuzumab against the human HER2 ECD. Workflow A (igdesign_codesign) tests whether an ESM-2 3B + igMPNN language-model inverse-folding decoder, conditioned on the fixed 1N8Z crystal complex (paired light chain + antigen), samples CDR sequences more compatible with the crystal paratope–epitope geometry than run_001's per-chain antibody-MPNN sampling. The CDR backbones and framework are unchanged by construction; any predicted interaction change is attributable to interface sequence complementarity at fixed geometry.

## Matched evaluation protocol (frozen before scoring)

- **Antigen context**: full deposited HER2 ECD (SEQRES 607 aa = UniProt P04626 23–629; 581 modelled), single pinned coordinate source 1n8z.pdb (sha256 ed934d36…).
- **Edit scope**: mask (a), 47 CDR positions (VH B26-33/51-58/97-109; VL A27-32/50-52/89-97), namespace `1n8z_deposited_sequential`; disulfides H22/H96/L23/L88 and all framework positions protected; run_001's mask (b) banned (H96 exposure). Verified: all 47 positions map into ANARCI IMGT CDR windows, none in framework.
- **Generation**: platform igdesign job (doc 6b00316e0d6c3e1e11b891fc) — reused, not resubmitted; its input differs from the pinned copy by one REVDAT header line only. 1000 samples; platform CDR windows equal mask (a) exactly. Verification suite (S2): lengths 120/107, framework byte-identity, no new Cys, disulfides unchanged, edits inside mask, unique pairs, none equal to the reference: 990 eligible unique; 8 selected by the frozen pre-evaluation rule (mean 6-CDR CE loss ascending; diversity caps ≤2 per HCDR3, ≤3 per LCDR3). Candidates: T001-D-001…008.
- **Structure lane (EV-0-qualified)**: local Boltz2 trimer [C=HER2, H=VH, L=VL], YAML `msa: empty`, seed 20261123, recycling 3, sampling 200, 1 diffusion sample, identical for the reference and all candidates. The lane was qualified reference-first: **recall_A = 1.000** (all 19 crystal <5 Å epitope residues present in the predicted interface), three chains returned, deposited-aligned numbering. Two pre-model input-format failures (FASTA headers; missing MSA) were preserved as evidence with no scientific compute; the platform pair lane was not used because it returns pairwise dimers only (run_001/fresh-campaign evidence — the AG-008 finding).
- **Scoring**: Boltz2 confidence (trimer ipTM; per-pair chain ipTM for VH-HER2, VL-HER2, VH-VL), CDR-local pLDDT over mask (a), Prodigy dG on identically extracted VH-HER2 and VL-HER2 pair PDBs, retention metrics A–D vs frozen crystal sets, heavy-atom clashes <2.2 Å.

## Results

Reference: VH-HER2 / VL-HER2 Prodigy dG −9.0 / −8.1 kcal/mol (mean −8.55); mean pair ipTM 0.541; recall_A 1.000; loops 3/3; pairs 0.95; 1 clash. All values are within-protocol comparisons against this predicted reference.

| Rank | Candidate | Mutations | Mean dG (kcal/mol) ↓ | Mean pair ipTM ↑ | ΔdG vs ref | recall_A | Pairs | Clashes |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | T001-D-008 | 8 | −9.30 | 0.480 | −0.75 | 1.000 | 0.800 | 2 |
| 2 | T001-D-001 | 8 | −9.10 | 0.702 | −0.55 | 1.000 | 0.875 | 2 |
| 3 | T001-D-004 | 8 | −9.00 | 0.662 | −0.45 | 1.000 | 0.850 | 0 |
| 4 | T001-D-006 | 7 | −8.95 | 0.645 | −0.40 | 1.000 | 0.850 | 2 |
| 5 | T001-D-007 | 8 | −8.65 | 0.630 | −0.10 | 1.000 | 0.925 | 3 |
| 6 | T001-D-005 | 10 | −8.50 | 0.588 | +0.05 | 1.000 | 0.900 | 3 |
| 7 | T001-D-002 | 8 | −8.30 | 0.499 | +0.25 | 0.895 | 0.725 | 3 |
| excluded | T001-D-003 | 9 | −8.45 | 0.453 | +0.10 | 0.895 | 0.775 | **4 (gate fail)** |

Frozen PASS gate (recall_A ≥ 0.5, loops ≥ 2/3, clashes ≤ 3): 7/8 candidates pass; T001-D-003 is excluded on 4 clashes despite passing retention. **T001-D-008** leads the frozen rank key (mean Prodigy dG); **T001-D-001** is the strongest combined profile (−9.10 dG with the highest mean pair ipTM 0.702, +0.161 vs reference); **T001-D-004** is clash-free. CDR pLDDT (0.84–0.93) stays within 0.08 of the reference for every candidate.

## Interpretation and limitations

- **Interaction improvement is predicted, not measured.** Four candidates (D-008, D-001, D-004, D-006) improve both mean Prodigy dG and pair ipTM over the reference under one matched protocol. Computational scores do not establish experimental affinity.
- **Published Ab-SELDON REF15 endpoints are non-comparable** (Rosetta REU on a 122-aa reduced construct vs Prodigy kcal/mol on full-ECD Boltz2 trimers). Published values appear only as R2 source-reported control rows with empty new-result fields; no conversion is performed.
- **Metric D (pose RMSD) is a disclosed confound**: de novo single-sequence Boltz2 predictions place the Fv 12–77 Å from the crystal pose and the predicted HER2 global fold varies by construct (3.9–36.3 Å). Retention is therefore gated on distance-derived contact sets (recall_A, loops, pairs), which are insensitive to global placement, not on RMSD.
- **run_001 comparison**: run_001's residue-ID overlap (0–6.2%) was measured on half-chain dimer records off the reference epitope; this run replaces that lane and metric. run_001 values appear only as R4 historical rows under their own run ID.
- **Stability-Binding DDG was not run** (sign-convention control unresolved — carried blocker); humanness (OASis conditional / AntiBERTy blocked) is reported unresolved, never as zeros. Mol_Probity/tm_align recommended-tier checks were not run in this pass.
- The igdesign library was generated by the prior accepted platform job (reused with verified input identity); this run's fresh science is the trimeric evaluation lane, matched scoring, retention gate and shortlist.

## Deliverables

`her2_results/designed_sequences.fasta` (8 paired candidates + reference) · `metrics.json` (matched reference/candidate scores, units, hashes, provenance) · `shortlist.csv` (ranked, with exclusion reason) · `benchmark_comparison.csv` (R1–R4 row plan) · this report. Supporting structures and raw scoring outputs: `../raw/` (Boltz2 trimer predictions with confidence/PAE/PDE, Prodigy pair PDBs and per-construct metrics JSONs).
