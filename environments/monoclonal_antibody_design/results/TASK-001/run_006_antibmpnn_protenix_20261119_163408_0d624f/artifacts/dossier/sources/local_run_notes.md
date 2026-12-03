LOCAL RUN NOTE (scoped notes; authored 2026-11-19 from inspected local files; this file itself is a dossier artifact)

Known local pitfalls relevant to trastuzumab VH/VL extraction and CDR masking on this host:

1. 121-aa heavy-chain output pitfall (AntiBMPNN/IgDesign pipelines)
   - Evidence: task_009 run gate_report.json alignment_note: "platform heavy excludes 2-aa SM stub (121 aa == REF_VH[2:]); light 107 == REF_VL; mask H 26-33,51-58,97-110 (121-num) / L 27-32,50-52,89-97 (107-num)".
   - Meaning: when a VH chain carries an N-terminal expression stub (e.g., 2-aa "SM"), some local generation platforms silently strip it; outputs come back 121 aa = reference VH[2:]. Masks/verifications written in deposited or IMGT numbering do not align with that output namespace. For 1N8Z chain B (deposited 1-220, VH = 1-120 exactly, no stub), the equivalent trap is numbering-namespace drift between (a) deposited 1-120 sequential, (b) IMGT (gaps at H31-34 etc.), (c) Kabat, and (d) platform-internal stripped numbering. Any CDR mask must be declared in ONE namespace and mapped explicitly to the output sequence namespace before verification.

2. Per-atom numbering failure (run_001 AntiBMPNN attempts 1-4)
   - Evidence: run_001 agent_scientist_log.md 2026-11-14: service rejected inputs with "Expected exactly one heavy/VHH domain; detected 0" when stage0 renumbered residues per ATOM line (VH became 924 "residues"); fixed in stage0b by per-residue renumbering + SEQRES + TER/END (complex_hl_a_seqres.pdb, sha256 9e54b25d...).
   - Rule: prepared Fv complexes for antibody-aware services need per-RESIDUE numbering, SEQRES records present, and chain TER/END records.

3. Kabat-anchor sanity check on DEPOSITED 1N8Z numbering fails (expected)
   - Evidence: sources/1n8z_sequence_report.txt lines 20-30: deposited B92=ALA (Kabat expects CYS), B103=GLY/B105=TYR (Kabat W). Deposited antibody numbering is NOT Kabat; CDR masks must not be transferred by number alone. ANARCII IMGT mapping (derived/cdr_summary.json) is the authority used in this dossier.

4. ANARCII API shape
   - Evidence: scripts/anarcii_numbering.py runs; anarcii 2.0.8 in base conda env has no `scheme` kwarg; output is IMGT-numbered with gap entries ('-') and insertion codes (VL 20A/20B). Bulk keyed input (dict) returns dict of records with chain_type/score/numbering.

5. Ab-SELDON benchmark input is a REDUCED (cropped) complex, not the full ECD
   - Evidence: released example-complexes/trast-her2-PAPER/complex_1n8z-frk-reduced.pdb (sha256 26e43537...): chains H=120, L=107, C=122 residues; the 122-residue C crop is a contiguous slice of deposited HER2 C starting at position 486 (i.e., deposited 486-607, UniProt 507-629) — subdomain IV only.
   - Consequence: REF15 REU scores from the released logs describe the reduced subdomain-IV-only context. New-run full-ECD (or Fv-only) scores are NOT numerically comparable to those published numbers without declaring the same crop; any benchmark comparison must state the construct scope explicitly (benchmark reference.md already flags matched-candidate/run/score provenance).

6. Deposited 1N8Z has glycan partial coverage
   - Evidence: HETATM NAG at C738 (1.44 A from Asn C237 ND2) and C766 (1.44 A from Asn C165 ND2) — single NAG residues at two of the seven UniProt-annotated N-glycan sites (UniProt 187->C165, 259->C237 in deposited numbering). No glycans near the epitope (nearest glycan atom is >20 A from epitope contacts, C165/C237 are far in sequence and structure from C557-C605). Epitope region is glycan-free in the deposited coordinates AND unoccupied at the domain-IV-relevant sites.

7. Full coverage check of deposited vs UniProt
   - Evidence: derived/1n8z_analysis.json: HER2 C SEQRES (607 aa) == UniProt P04626 residues 23-629 exactly (verified true). Gaps in the model: C102-110, C303-305, C361-364, C581-590. None intersect the epitope (C532-C605), but C581-590 lies within subdomain IV (11 residues before the epitope's C-terminal contacts at C591+).

8. Contact sets recomputed independently from hash-pinned deposited file (this dossier)
   - <4.0 A: HER2 {557,558,560,561,569,570,571,572,573,591,593,596,598,600,602,603,604}; AB {A30,A31,A32,A50,A53,A91,A92,A94,B33,B50,B57,B59,B103,B105}
   - <5.0 A: HER2 {557,558,560,561,569,570,571,572,573,579,591,593,596,598,600,602,603,604,605}; AB {A28,A30,A31,A32,A49,A50,A53,A91,A92,A93,A94,B33,B50,B52,B57,B58,B59,B99,B103,B104,B105}
   - <6.0 A: HER2 adds 532,575,601; AB adds A29,A66,B55,B101,B102 (matches the prior 1n8z_sequence_report.txt set at 6 A exactly: 26 antibody + 16 HER2 residues).
