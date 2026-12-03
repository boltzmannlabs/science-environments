# Workstream 1 — Reference evidence verification
Task: task_005_gal3bp_glycan_aware_interface_refinement (NEW campaign fresh_mab_campaign_20261120T071458Z)
Subagent run: sa-0-7b0c8342 | Phase: research/readiness (no scientific execution performed)
Date: 2026-11-20

## 1. Verified inputs (sha256 vs intake manifest)

Intake manifest: /home/boltzmann10/MONOCLONAL_SUBAGENT/fresh_mab_campaign_20261120T071458Z/task_005_gal3bp_glycan_aware_interface_refinement/intake/input_hashes.sha256

Path-note: the working tree resolves at `/home/boltzmann10/new_agent_scienie_env/...` (the "scienece" spelling). `/home/boltzmann10/new_agent_science_env/...` does NOT exist. All reads used the resolving variant.

| File | sha256 | Matches intake |
| --- | --- | --- |
| .../gal3bp_w1_ref_complex/bdbv43_vhvl.fasta | 3ac50b562d9128443105b27da3d112685b939ce9a7221e568ad66e881588fdd2 | true |
| .../gal3bp_w1_ref_complex/AF-Q08380.pdb | d6f75334557e3340d73b27e92e5919328ccc308101efc57b5ccd3ac93ab8a109 | true |
| .../gal3bp_w1_ref_complex/7kew.pdb | 6cd2ea8a143ca36cbc0ebd2f1acd0e82d4a91ffc60e8b00d2b2b5eb15b2246ae | true |
| .../gal3bp_w1_ref_complex/ref_rank1_clean.pdb | 9c3047523e991e4e6d77a9b953c0dd9c5506d002d571d6f39d9413a94f12c230 | true |
| .../gal3bp_w1_ref_complex/vhvl_index_map.tsv | 915be2d93467e84e0f457763544f86fce9ad183cbf5159bca2c68b0c8b943f69 | not in intake manifest (manifest lists only the 4 files above); hash recorded for continuity |

Additional local files present in the same directory (not intake-manifested, read for context): Q08380.fasta, Q08380.xml (UniProt record), anarci_out, w1_inputs.json, SHA256SUMS.json.

## 2. BDBV-43 VH/VL extraction and pairing (verified file facts)

- bdbv43_vhvl.fasta contains exactly two records:
  - `>BDBV43_VH|7KEW|chain_G|variable` — 122 aa: QVQLVQSGAEVKKPGSSVKVSCRASGDSFSRKYGISWVRQAPGQGFEWMGTIMPIVGLTTSAQKFQGRVTITADKSTSTAHMELNSLTSEDTAIYYCARDEIIGARPHWFDSWGQGTLVTVS
  - `>BDBV43_VL|7KEW|chain_J|variable` — 106 aa: EIVMTQSPAIMSVSPGKRATLSCRASQSVSSNLAWYQRKPGQAPRLLIYGSSTRATGIPARFSGSGSGTEFTLTISSLQSEDFAVYYCLQYYNWPRTFGQGTKVEI
- Pairing: FASTA headers declare VH=7KEW chain G, VL=7KEW chain J. Verified in 7kew.pdb: chain G has 931 atoms/122 residues and chain J has 815 atoms/106 residues — identical atom/residue counts to ref_rank1_clean.pdb chains A and B.
- Numbering-map consistency (vhvl_index_map.tsv): VH rows 1–122 sequential index → IMGT-style positions 1–112 with insertions 35A, 52A, 82A, 82B, 82C, 100A–100E; VL rows 1–106 → positions 1–106 with no insertions. Residue identities in the map match the FASTA sequences residue-by-residue (e.g., VH map GLN-1…SER-122; VL GLU-1…ILE-106). ref_rank1_clean.pdb chains A/B are numbered 1–122 / 1–106 (sequential, matching the map's first column).
- ANARCI record (anarci_out): human heavy chain, most identical germlines IGHV1-69*02 (0.82) / IGHJ5*01 (0.93), IMGT scheme. (File fact; germline call is ANARCI's, not independently re-verified.)

## 3. ref_rank1_clean.pdb characterization (verified file facts)

- 3 ATOM chains, single model, no header/REMARK/title lines (stripped file):
  - Chain A: 931 atoms, 122 residues — antibody VH (sequence identical to bdbv43_vhvl.fasta VH; exhaustively compared, exact match).
  - Chain B: 815 atoms, 106 residues — antibody VL (exact FASTA match).
  - Chain C: 4457 atoms, 567 residues — Gal-3BP antigen. Sequence exactly equals the mature construct (full-length 19–585, signal 1–18 removed) recorded in w1_inputs.json; chain numbered 1–567 (mature numbering).
- Glycan atoms: NONE. No HETATM records of any kind; zero NAG/FUC/MAN/BMA residues. The "glycan-aware" analyses in prior runs used a modeled/simplified glycan representation, not coordinates in this file.
- Provenance: modeled complex (prior-run Boltz2/AF2-Multimer rank-1 cleaned product, per run_001 workflow.md), NOT an experimental structure and NOT the study's reference model.

## 4. 7kew.pdb context (verified file facts)

- HEADER: VIRAL PROTEIN/IMMUNE SYSTEM, 13-OCT-20. TITLE: Bundibugyo virus GP (MUCIN deleted) bound to antibody Fab BDBV-43. EXPDTA: ELECTRON MICROSCOPY, resolution 4.16 Å (REMARK 2).
- Content: 3 copies of GP + Fab assembly (GP chains A/B/C 227 res; VH chains G/H/I 122 res; VL chains J/K/L 106 res; chain D/E/F 95 res, 511–611).
- Glycans present but on the VIRAL GP antigen (NAG/BMA/MAN on chains M,N,O,P,Q,R; single partial NAG of 14 atoms on each of A,B,C). These are Ebola-GP glycans, NOT Gal-3BP glycans — 7kew supplies the BDBV-43 Fab scaffold only; its glycosylation is irrelevant to the Gal-3BP target context.
- Extensive REMARK 465 missing residues (e.g., GP 194–214/281–343, VH CDR-H3 region 100A–100E present but flanks disordered, VL 107–214 absent, i.e., only variable domains are resolved).

## 5. E1 epitope mapping status

- NOT FOUND as an explicit residue list in any supplied input file or in benchmark reference.md. reference.md records only E1-derived aggregates (glycan-associated ΔSASA 2.9 Å²; ~67% H-bond share; 161 reference-complex interactions) with no residue enumeration.
- What exists instead (prior-run provenance, read-only): `run_001_antibmpnn_interface_refinement/code/gal3bp_w1_ref_complex/interface_map.py` derives a contact-based epitope from the computational assembly and embeds the caveat (verbatim from file): "epitope mapped on the computational ternary assembly (Boltz2 pair models), not on the study's unavailable reference model; paper-defined E1 could not be verified (NEEDS_INPUT)". A recovered run_002 script passes `--epitope-range 276-350` (mature numbering) as a working assumption.
- Status: paper-defined E1 residues = NEEDS_INPUT. Any E1 window used in this campaign is a derived/assumed mapping and must be labeled as such.

## 6. Mut1 record status

- Recorded in benchmark reference.md (published aggregates only): 165 unique Mut1-complex interactions (vs 161 reference); Mut1 interface-stability outcome "no replica exceeded 5 Å" across 3 heated-MD replicas. Task md instructs retaining Mut1 as a published control, not regenerating it.
- NOT FOUND anywhere: Mut1 sequence, mutation list (which residues were mutated relative to BDBV-43), per-replica values, or any per-residue data. Prior-run metrics.json (results/run_001.../metrics.json) records verbatim: "study full text unobtainable; Mut1 sequences/metrics NEEDS_INPUT; retained as published comparison control only, not re-generated".
- Published source locator (from reference.md): DOI 10.1016/j.compbiomed.2026.111550; full-text mirror repositorio.usp.br (Methods 2.1, 2.6–2.8, Section 3.2/Figure 3). Sequence-level Mut1 comparison is blocked until the full text supplies the mutation set.

## 7. Glycosylation assumptions

- UniProt Q08380 (local Q08380.xml, file facts): signal peptide 1–18; 7 annotated N-linked (GlcNAc) glycosylation sites at full-length positions 69, 125, 192, 362, 398, 551, 580; domains SRCR / BTB / BACK annotated. w1_inputs.json records the same 7 sites and the mature-offset set 51, 107, 174, 344, 380, 533, 562 — arithmetically consistent with −18 offset (69→51 … 580→562; all seven check out).
- 7kew glycosylation: present but on Ebola GP (see §4) — irrelevant to Gal-3BP.
- AF-Q08380.pdb: "ALPHAFOLD MONOMER V2.0 PREDICTION" (title, 01-AUG-25 release line), full-length 585 residues incl. signal peptide, single model, NO glycan atoms. Predicted model — must not be treated as an experimental PDB structure (task constraint, and header confirms prediction status).
- ref_rank1_clean.pdb: no glycan coordinates (see §3). Glycan-aware metrics in the saved benchmark (comparison.md "simplified glycan occlusion", e.g., 245.3 Å² reference / 213.3–222.2 Å² candidates) come from a simplified local occlusion model, not resolved glycans.

## 8. Uncertainties and affected-stage blockers

1. E1 residue mapping NEEDS_INPUT (blocked stage: epitope-restricted design + matched E1 ΔSASA comparison). Workaround used by prior runs: derived contact map on the modeled assembly; must stay labeled as non-paper E1.
2. Mut1 sequence/mutations NEEDS_INPUT (blocked stage: sequence-level benchmark comparison; benchmark_comparison.csv already flags "not_comparable"). Aggregate-count comparison (161 vs 165 interactions; 5 Å replica boundary) remains available.
3. Reference complex is computational (Boltz2/AFM rank-1), not experimental; the study's own reference model was never obtained. BDBV-43 is an anti-Bundibugyo-GP antibody used as a computational scaffold — no experimental Gal-3BP binder status (task md states this explicitly).
4. Gal-3BP glycan context is modeled/simplified only (no glycan coordinates in any input); UniProt glyco sites are annotations, not structures.
5. AF-Q08380 is a predicted full-length model including the signal peptide (1–18) — residue numbering in design contexts must use mature 1–567 numbering as in ref_rank1_clean chain C.
6. vhvl_index_map.tsv is not covered by the intake manifest; treated as trusted-with-recorded-hash, flag for MAIN if strict manifest coverage is required.
7. Oligomeric context: Gal-3BP oligomerization not represented in any supplied file (monomeric antigen chain only) — w1_inputs.json records back-domain range (mature 242–342) relevant to oligomerization but no assembly.

## 9. Verified facts vs inference

- Verified file facts: hashes (§1), FASTA contents, chain atom/residue counts, sequence identity checks (exhaustive string comparison of PDB-derived vs FASTA vs w1_inputs mature construct), UniProt XML annotations, 7kew header/REMARK content, absence of glycan atoms, presence/absence of E1 and Mut1 records in the searched files.
- Inference (labeled): identification of ref_rank1_clean as a Boltz2/AFM modeled product relies on prior-run workflow.md/logs; the file itself is headerless. ANARCI germline calls are accepted as recorded, not re-run.

Machine-readable companion: findings.json (same directory).
