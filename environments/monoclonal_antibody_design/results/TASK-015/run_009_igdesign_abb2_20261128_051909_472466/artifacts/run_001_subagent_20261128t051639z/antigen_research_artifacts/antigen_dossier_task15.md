# Antigen dossier — Task 15 (IL36R / spesolimab CDR redesign repair)

Worker: antigen-researcher-v2 | Phase: research | Date accessed: 2026-11-28 UTC
Scope: antigen identity, authoritative structure, accessions, VH/VL pairing, CDR/numbering,
interface + glycosylation residues relevant to masks/atoms/alignment, source conflicts.
Research only: no model inference, jobs, uploads, installs or DB edits performed.

## 1. Identity (supported)
- Antigen: human interleukin-1 receptor-like 2 (IL1RL2 / IL-36R / IL1RRP2), UniProt
  **Q9HB29** (reviewed, Swiss-Prot; 575 aa canonical isoform Q9HB29-1; gene IL1RL2, HGNC:5999).
- Reference antibody: **spesolimab** (INN 10845; BI 655130 / BI00655130; SPEVIGO),
  humanized **IgG1-kappa** (Fc effector-silenced, L234A/L235A per vendor/IMGT). The
  structural reference is the **Fab fragment**, not full IgG.
- The task `Spesolimab-IL36R.csv` and `native_cdrs.json` both label target IL36R,
  reference Ab Spesolimab — consistent with the primary records.

## 2. Authoritative structure (supported)
- **PDB 6U6U** ("IL36R extracellular domain in complex with BI655130 Fab"), X-ray,
  2.31 Å, deposited 2019-08-30, released 2020-04-22, entry v2.2; primary citation
  Larson ET et al., Protein Sci 2020;29:1679-1686 (PMID 32239732, doi:10.1002/pro.3862).
- The task input `src/inputs/6u6u.pdb` is BYTE-IDENTICAL to the RCSB download
  (SHA-256 0394e403b0bea88fb6b38f96b489214a39446a99ca4e0b5060ed1643464b0d5b).
  It is the native experimental coordinate set, not a repaired/modelled derivative.
- Related newer records: **9ETH** and **9ETI** (IL-36R D1-D2 [20-220] + spesolimab Fab
  + small molecules 36R-P192 / 36R-D481, 2.4 Å; Nature Communications 2025,
  doi:10.1038/s41467-025-56601-7). Information leads only; the task protocol is pinned to 6U6U.
- The `complex_hlr_6u6u.pdb` task derivative is a cropped/stripped copy
  (chains H 1-221, L 1-214, R 21-217; no HETATM/glycan/waters; SHA-256
  0c41871ea7e8fdeaa9d77e83d9636d50d9697783a8cc496358bc7538b1f9a7a0). Distinct artifact
  from native 6U6U — do not treat as experimentally observed coordinates.

## 3. Construct / chains (supported)
6U6U COMPND/DBREF and observed ATOM records:
- Chain **H** (Fab heavy, human, CHO/Cricetulus expression): auth 1-221, 221 CA residues,
  IGHV1 (SAbDab). Begins QVQLVQSGAEVKKPGASVKVSCKAS… ends …KPSNTKVDKRVEPKS.
- Chain **L** (Fab kappa light): auth 1-214, 214 CA residues, IGKV3 (SAbDab).
  Begins QIVLTQSPGTLSLSPGERATMTCTASSSVSSSYFH… ends …KSFNRGE.
- Chain **R** (receptor): DBREF to UniProt Q9HB29 residues 21-215; observed ATOM 21-217
  (197 residues, no gaps) = extracellular Ig1-Ig2 fragment; 216-217 = HH (His-tag tail).
  COMPND notes fragment 20-215; the newer 9ETH/9ETI work used 20-220. Full extracellular
  domain is UniProt 20-335; TM 336-356; cytoplasmic 357-575.
- Modeled receptor sequence (auth 21-217) starts GCKDIFMKNEILSASQPFAFNCTFPPITSGEVSVTWYKNS…

## 4. VH/VL pairing and CDR / numbering (supported)
- Pairing is the covalent Fab H+L from BI00655130 (both chains engineered human);
  antigen-binding site is H+L heterodimer, receptor chain R. Do not swap to another
  kappa/lambda or another IGHV.
- The task uses **native contiguous PDB numbering on chain H** (not IMGT). Verified against
  the 6U6U chain H sequence (src/code/prep_complex_pdb.py CDR_EXPECT):
  - HCDR1 = H26-33 **GYSFTSSW**
  - HCDR2 = H51-58 **INPGNVRT**
  - HCDR3 = H97-108 **TVVFYGEPYFPY**
  These exactly match `native_cdrs.json` and the positive-control row of the CSV.
  N-terminal residue of chain H is Gln at position 1 (pyroglutamate risk not assessed).

## 5. Interface residues relevant to masks / alignment (artifact_observed, computed <4.0 Å)
- Heavy-chain paratope residues contacting R: H27,28,30,31,32,33,35 (CDR1 region),
  H47,50,52,54,55,57,59 (CDR2 region), H99,100,101,102,103,104 (CDR3 region).
- Light-chain paratope contacting R: L32,33,51,92,93,94,95,97.
- Receptor epitope on chain R (auth numbering): 87, 113,114,115, 117,118,119,120,121,
  122,123,124,125,126,127,128,132,164,165,166,190,191,192,211,212,213.
  Dominant D1-D2 loop contacts (113-132) plus 164-166 and 190-192/211-213.
- Literature: epitope is at the loop connecting D1 and D2, remote from the putative
  cytokine and accessory-protein (IL-36RAcP) binding surfaces; mechanism is noncompetitive/
  allosteric (Larson 2020; bioRxiv 2025.02.22.639629). Any redesign protocol must keep the
  designed CDRs contacting this D1-D2-loop epitope, not the cytokine site.

## 6. Glycosylation relevant to atoms / alignment (artifact_observed + source_reported)
- UniProt Q9HB29 lists 9 N-linked sequons: N41,N59,N109,N127,N184,N234,N250,N266,N299.
  Within the 6U6U construct (21-217) the sequons present are N41(NCT), N59(NSS),
  N109(NLT), N127(NLS), N184(NVS).
- Experimentally observed NAG in 6U6U: chain A NAG1 attached to receptor **Asn41**;
  chain R NAG303 attached to receptor **Asn109** (glycan renumbered into chain R's
  numbering space; nearest Asn ND2 1.44 Å). Additional NAG2 on chain A.
  No glycan modeled at N59/N127/N184 — absence of coordinates is not biological absence.
- Implication: any atom mask/alignment that strips HETATM will remove the N41/N109 glycan;
  keep a reversible residue map if glycan-inclusive context is required.

## 7. Source conflicts (consequential)
- **Target naming conflict**: Thera-SAbDab annotation on the 6U6U record labels the target
  "IL36RN". IL36RN is the gene for IL-36Ra (the antagonist cytokine), a different protein.
  IMGT/mAb-DB, SAbDab antigen name, GeneCards, UniProt Q9HB29 and the primary literature all
  identify the target as IL1RL2 / IL-36R. Resolution: treat "IL36RN" as a database label error;
  the antigen is IL1RL2. Do not use IL36RN as the design target.
- **Construct range conflict**: COMPND says residues 20-215; observed ATOM is 21-217
  (with His-tag HH at 216-217); the 2025 co-crystal work used 20-220. Preserve the exact
  6U6U chain R numbering for the pinned protocol.
- **Target-chain gap**: full-length receptor extracellular domain extends to 335; only
  Ig1-Ig2 (21-217 region) is present in 6U6U. Binder access in a membrane/full-length
  context is not established by this structure.

## 8. Uncertainty / not assessed
- Pyroglutamate at H1, actual glycosylation microheterogeneity, and the effect of removing
  the Fab constant domains on paratope geometry were not assessed.
- Negative/competition binding data for designed variants are execution results, not antigen
  facts; the CSV positive-control KD 0.964 nM is task-reported and not independently verified.
- repair_brief.md was not in this worker's authorized read set and was not read; the canonical
  repair_packet.json (checksum verified 18bf4d2f…ed32) was used verbatim. No denial occurred in
  this worker's context.
