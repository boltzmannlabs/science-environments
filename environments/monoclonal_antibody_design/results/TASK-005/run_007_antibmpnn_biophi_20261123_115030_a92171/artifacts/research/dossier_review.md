# Independent dossier review — task_005_gal3bp_glycan_aware_interface_refinement

Reviewer: antibody-evidence-reviewer (subagent run sa-0-4bc46544) | Date: 2026-11-19 UTC
Method: recomputed hashes; re-extracted Fv chains from `sources/7KEW.pdb` with Biopython 1.88 (ATOM + SEQRES); re-parsed `sources/Q08380_uniprot.txt` SQ block (585 aa; identical to `Q08380_sequence.txt`); re-verified E1/E2/glycan/contact residues by position; ran ANARCI (installed, IMGT scheme) on the verified VH/VL; grepped every retained source snapshot for manuscript-claim strings; inspected both immutable inputs and the benchmark tree.

## 1. Hash verification (recomputed 2026-11-19)

| File | Declared | Recomputed | Result |
|---|---|---|---|
| task_005_...md (immutable spec) | 746f0c03a1cad5577434f59ca4c0eba6191bda3eb85e135d8b88dcd6f6515b09 | same | match |
| reference.md (immutable benchmark) | 76e0822d8c9666c2e0a5206d9342a65a5d7a2d653fc8144f063f2cd45a7d028b | same | match |
| research/antigen_dossier.md | 46e4e890fbb40ae394e8981efb35b033d109a8b11ba36b7cbd0d125bf37d3f43 | same | match |
| research/antigen_dossier.json | 9038a2989b2ae0a262b05a922ca450875702cc6d13fc892d33a94195e3038152 | same | match |
| research/sources/search_log.md | 462603272a885bc64ee6eff60ec14c1f1c010630efdba437ad2ae15a2106f0f2 | same | match |

No mismatches; audit proceeded.

## 2. Claim-level findings

### Confirmed against supplied artifacts

1. **VL sequence exact.** Dossier VL (106 aa, E1–I106, `EIVMTQSP...GTKVEI`) is byte-identical to 7KEW chain J ATOM records; identical across all three copies (J/K/L). SEQRES chain J carries the VL at SEQRES index 19 followed by K107 — dossier's "K107 present in SEQRES; resolved Fv ends I106" confirmed.
2. **VH sequence exact (JSON record).** Dossier JSON VH (122 aa, ends `...TLVTVS`) is byte-identical to 7KEW chain G ATOM records; author numbering Q1–S112 with insertion codes 35A, 52A, 82A–82C, 100A–100E as recorded; identical across G/H/I.
3. **7KEW identity/chain map.** TITLE: "BUNDIBUGYO VIRUS GP (MUCIN DELETED) BOUND TO ANTIBODY FAB BDBV-43"; COMPND assigns G/H/I = BDBV-43 Fab heavy, J/K/L = light; DBREF G −18..217 and J −17..214 — all as the dossier states. No Gal-3BP chain exists in 7KEW (antigen chains are Bundibugyo GP/GP2).
4. **E1 mapping fully consistent with supplied Q08380.** Recomputed from the SQ block: T220, F227, D254, S256, F257, M259, P260, Y264 all match; 292–299 = QAEAWPSV. Mature chain Val19 (canonical[18]='V'), 585 aa, entry v214 — as stated.
5. **Glycan sites.** N69/125/192/362/398/551/580 are all Asn in the canonical sequence, and UniProt CARBOHYD features exist at exactly those seven positions.
6. **Published metric anchors present in reference.md** (quoted): line 13 "**161**"; line 14 "**165**"; line 15 "Approximately **67%**"; line 16 "**5 Å**"; line 17 "**No replica exceeded 5 Å**"; line 18 "**3**"; line 19 "**2.9 Å²**"; line 20 "**7.0 Å²**"; line 21 "Approximately **1,299 Å²**"; cautions at lines 23/29–31 ("More contacts alone do not demonstrate improved affinity", "A threshold is not a reported mean"). The dossier's citation of these anchors is accurate.
7. **No experimental Gal-3BP–antibody complex and no modeled-complex coordinates in the supplied materials.** UniProt DR PDB lines list only 1BY2 (X-ray 2.00 Å, A=18–133) and 6GFB (X-ray 2.08 Å, A/B=124–250); the task and benchmark trees contain only .md/figures (no PDB/mmCIF anywhere); 7KEW's antigen is Bundibugyo GP. The regeneration requirement for any matched comparison is real.
8. **E2 numbering conflict is real.** Paper E2 identities at 258/265/292/294/295/297/298/302/330 (W/L/A/L/E/L/C/L/S) all mismatch canonical Q08380 (Q/A/Q/E/A/P/S/D/W) — while E1 residues at overlapping positions (292–299) match. The dossier recorded this correctly, including that E2 shares position 292 with E1 yet asserts a different residue, proving the two lists are not on one common canonical basis.
9. **Antigen-side Mut1 contact partners match canonical numbering:** K187, K229, A233, A269, D302, E337, E338 all confirmed in the supplied sequence — supports canonical numbering for the paper's antigen-side interaction analysis (E1 vicinity).
10. **Mut1 mutation identity is resolvable and unambiguous on the verified sequences:** exactly one Leu in the VH CDR-H2 window under any convention (author/Kabat 56; IMGT 64; sequential 58) → "Leu→Asp in CDR-H2" has a unique target; VL position 91 is Tyr in both author/Kabat and sequential numbering.
11. **UniProt domain/biology block** (SIGNAL 1..18, CHAIN 19..585, SRCR 24..124, BTB 153..221, BACK 260..360, oligomerization/dimer literature pointers) matches the supplied entry.

### Unconfirmed (no retained verbatim artifact)

1. **Mut1 definition text** (L58D CDR-H2 + Y91D CDR-L3, Ab-SELDON, "two-point mutations") — **not present in reference.md** (which contains only the metric table and criteria). None of the retained source snapshots (jina_sd.txt, sd_pdf.pdf, sd_article.html, jina_usp.txt, doi_landing.html, elsevier_api.xml, epmc_search.json, wb_*.html) contains "Mut1", "L58D", "Y91D", "Ab-SELDON", "salt bridge", "GlycoSHIELD", "poly-LacNAc", "REF15", or "1299". `sd_pdf.pdf` (1.2 MB) is not a PDF (bot-block payload); `jina_sd.txt` is a captcha page. The search log asserts verbatim manuscript fragments were retrieved via server-side extraction, but no snapshot of those fragments was saved — the claims are plausible and internally consistent, yet unverifiable from retained evidence.
2. **Mut1 contact prevalences** (L58D–K187 50%; R54–D302 83%/79%; Y92–R105 55%/49%; I103–K229 38%; R106–A233 75%; W109–A269 34%; preserved R54–E338, S76–E337) — manuscript-only, unretained.
3. **Protocol/setting details** — hMD temperature schedule, GaMD 3×200 ns dual-boost σ0=6 kcal/mol, PLIP counting basis, blind docking 32/250, site-directed top-250 REF15 ranking, scaffold-search hits (6B3S/6VGR/7UVO/8EPA), AF2/AF3 model-selection narrative, GlycoSHIELD poly-LacNAc ensembles, qualitative BioPhi humanness comparison — all manuscript-only, unretained.
4. **N362 occupancy evidence.** The supplied UniProt CARBOHYD 362 feature carries **no /evidence line** (unlike the other six sites) and no RP reference mentions ASN-362. "All experimentally evidenced" is overstated for this site; the sequence feature (Asn at 362) itself is confirmed.
5. **Independent RCSB check.** Saved `rcsb_q08380.json` is an HTTP 400 error; `rcsb_ft.json` is an unfiltered 1976-entry text search. "No additional Q08380 entries" rests solely on the UniProt DR cross-references (adequate single-source basis, but the recorded independent check did not retain a valid result).

### Contradicted / defects

1. **Numbering-scheme attribution for the paper's antibody labels is contradicted.** The dossier asserts the paper's L58 is "IMGT-standardized" and equals 7KEW Kabat L56. Independent ANARCI (IMGT) numbering of the verified VH gives **IMGT 58 = Pro** and the unique CDR-H2 Leu at **IMGT 64** — the paper's L58 cannot be IMGT 58. Instead, every paper label matches the **sequential index of the VH construct string** exactly (58=L, 103=I, 106=R, 109=W; VL 54=R, 76=S, 91=Y, 92=Y) and differs from 7KEW author numbering (author 103=W, 106=G, 109=V). The mutation-identity conclusion survives (unique Leu), but any downstream CDR mask built on the dossier's IMGT/Kabat equivalence would mislocate positions.
2. **Dossier .md VH sequence block defect.** Labeled "122 res, Q1–S112" but the pasted string is 123 aa — one extra trailing S (= CH1 S113, present in SEQRES only). The JSON record is correct (122). Copying the .md string would silently append a spurious Ser to VH.
3. **E1 domain attribution overstated.** Dossier calls E1 "(BACK domain … E1 lies within UniProt BACK 260–360 and BTB-adjacent region)". In the supplied entry, T220 lies inside BTB (153..221); F227/D254/S256/F257/M259 fall in the 222–259 inter-domain segment; only P260/Y264/Q292–V299 are within BACK 260–360. Epitope-level annotation should read "spans BTB–BACK boundary region", not "BACK domain".
4. **"7 N-linked sites … all experimentally evidenced"** — overstated for N362 (see unconfirmed #4).

## 3. Impact on downstream workflow selection

- **Regeneration is mandatory**: no experimental or modeled reference-complex coordinates exist in any supplied material, so a matched comparison must rebuild the reference context in-house (AF2/AF3-style antigen model + glycan model + docking pose) under the published definitions, and manuscript-only values (165 interactions, contact prevalences, protocol parameters) can be cited only as source-reported literature anchors, never as locally reproduced baselines.
- **Edit masks must be built from the verified 122/106-aa sequences with an explicit sequential↔author-Kabat↔IMGT residue map** (ANARCI is installed and was exercised here); the paper's bare residue labels are sequential-index based and must not be interpreted as IMGT or Kabat. Mut1 control = unique CDR-H2 Leu→Asp + VL position-91 Tyr→Asp on those sequences.
- **E1 mapping is safe to use** on UniProt canonical numbering (identities verified; antigen-side contact residues corroborate); E2 must not be used until its numbering basis is resolved.
- **VH source of truth = the JSON record / chain G ATOM records**, not the .md sequence block (extra-S defect).

Single most important consequence: the campaign cannot do a byte-matched or coordinate-matched reproduction of the published complex — it must regenerate the modeled reference under matched definitions while anchoring antibody edits to independently numbered verified sequences, and label all unreproducible published numbers as source-reported.

## 4. Provenance

- Inputs audited: antigen_dossier.md/.json (hashes above), sources/search_log.md, sources/Q08380_uniprot.txt (e362f819b6cf79356c3b25aca01313d00b15ef2e2373cc78f60dc0b21e288fa3), sources/7KEW.pdb (6cd2ea8a143ca36cbc0ebd2f1acd0e82d4a91ffc60e8b00d2b2b5eb15b2246ae), immutable task spec and reference.md (hashes above), benchmark tree listing (reference.md, comparison.md, figures/).
- Tools: sha256sum; Biopython 1.88 PDBParser; ANARCI (IMGT); local sequence arithmetic. Self-consistency checks on supplied files only; no independent second source for manuscript-only claims was available.
- Review artifacts: this file and dossier_review.json (hashes recorded in the parent handoff and below).
