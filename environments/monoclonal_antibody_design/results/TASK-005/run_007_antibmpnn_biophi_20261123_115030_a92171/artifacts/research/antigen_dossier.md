# Antigen/Study Dossier — task_005_gal3bp_glycan_aware_interface_refinement

Date: 2026-11-19 (UTC) | Specialist: antigen-research-scientist | Subagent run: sa-0-0922000c

## 0. Immutable input verification (sha256, before any dependent work)

| Input | Expected | Actual | Status |
|---|---|---|---|
| task_005_...md | 746f0c03a1cad5577434f59ca4c0eba6191bda3eb85e135d8b88dcd6f6515b09 | 746f0c03a1cad5577434f59ca4c0eba6191bda3eb85e135d8b88dcd6f6515b09 | match |
| reference.md (2863 B) | 76e0822d8c9666c2e0a5206d9342a65a5d7a2d653fc8144f063f2cd45a7d028b | 76e0822d8c9666c2e0a5206d9342a65a5d7a2d653fc8144f063f2cd45a7d028b | match |

## A. Verbatim study extraction

### Study identifier
- Paper: "Overcoming structural complexity in Galectin-3BP through an integrative computational antibody design workflow", Costa AHS, Gaieta EM, Albuquerque AO, Souza JS, Almeida DS, Sampaio JV, England P, Sartori GR, Silva JHM. **Computers in Biology and Medicine 204 (March 2026) 111550** (13 pp + SI).
- DOI: **10.1016/j.compbiomed.2026.111550** | PII S0010482526001125 | PMID 41690254 | CC-BY 4.0 (CAPES-sponsored hybrid OA).
- Full text obtained via search-engine server-side extraction of the USP repository copy (repositorio.usp.br/directbitstream/383020dc-ab48-4ab6-9bf9-81898eee73c7/3292201.pdf); direct host access blocked from this network (TCP timeout to 143.107.154.37). Sections 2.1, 2.6–2.8, 3.1–3.4 retrieved.

### Modeled complex description (all coordinates PREDICTED/COMPUTATIONAL)
- Antigen: Gal-3BP (Q08380, signal peptide excluded). Monomer modeled with **AlphaFold2 (model AF-Q08380-F1-v6)**; multimers (di/tetra/hexa/octamer) with **AlphaFold3**. Model choice by pLDDT/PAE + VoroMQA. **Dimeric state prioritized** (predominant extracellular form; stabilizes disordered loops; tetra/hexa/octamer lower confidence; dimer+hexamer the only forms matching microscopy). Low-confidence **Ser386–Arg416** loop excluded from epitope mapping.
- Glycan model: **GlycoSHIELD** conformational ensembles of **poly-LacNAc** N-glycans at residues **69, 125, 192, 362, 398, 551, 580**; ΔSASA quantified with CPPTRAJ (AmberTools24).
- Antibody scaffold: **BDBV-43 Fab from PDB 7KEW** (cryo-EM, Murin/Ward 2021, Bundibugyo virus GP glycan-cap antibody; experimental antibody structure, but its binding to Gal-3BP is modeled only). Scaffold chosen by 3D-Zernike/FP-Zernike similarity search of AbSet (Euclidean ≤ 2.5; hits 6B3S, 6VGR, 7KEW, 7UVO, 8EPA; filtered for resolved/no gaps, human, κ-chain).
- Complex poses: blind docking (32/250 poses at target site) then site-directed docking (top 250 water-refined models, **REF15** score ranking, Suppl. Table 2).
- Mut1 generated with **Ab-SELDON** (mutagenesis module only, default parameters); RAbD designs discarded (4/5 had no modifications; remainder failed 5 Å hMD).

### BDBV-43 VH/VL sequences (extracted from PDB 7KEW chains G/J, first copy; author Kabat-style numbering with insertion codes)
- **VH (122 res, Q1–S112):**
  QVQLVQSGAEVKKPGSSVKVSCRASGDSFSRKYGISWVRQAPGQGFEWMGTIMPIVGLTTSAQKFQGRVTITADKSTSTAHMELNSLTSEDTAIYYCARDEIIGARPHWFDSWGQGTLVTVSS
- **VL (106 res, E1–I106):**
  EIVMTQSPAIMSVSPGKRATLSCRASQSVSSNLAWYQRKPGQAPRLLIYGSSTRATGIPARFSGSGSGTEFTLTISSLQSEDFAVYYCLQYYNWPRTFGQGTKVEI
  (VL Kabat K107 present in SEQRES; resolved modeled Fv ends I106. Constant domains excluded — study used Fv.)
- 7KEW chain G = BDBV-43 Fab heavy (DBREF −18..217), chain J = light; three copies (G/J, H/K, I/L). Downloaded: sources/7KEW.pdb.

### Mut1 definition (exact, from manuscript text)
- "**two-point mutations**" relative to BDBV-43, from Ab-SELDON:
  1. **L58D in CDR-H2** — "established a persistent salt bridge with Lys187, observed in 50% of the sampled conformations".
  2. **Y91D in CDR-L3** — "not introducing novel stable interactions".
- Numbering: paper states PLIP residue numbering standardized to the reference PDB; BioPhi/CDR definitions per **IMGT**. Cross-check vs 7KEW: VL matches Kabat exactly (Y91=Tyrs ✓, R54 ✓, Y92 ✓, S76 ✓). VH: the only Leu in CDR-H2 is **Kabat L56** (…I52 M53 P52A I53 V54 G55 **L56** T57 T58…), so paper "L58" = 7KEW Kabat L56 under the study's IMGT-standardized scheme; CDR-H3 contacts "Ile103/Arg106/Trp109" likewise map to 7KEW Kabat I103-region residues (W103/G106/V109 under raw author numbering). **Numbering-scheme reconciliation flag** — unambiguous in mutation identity (CDR-H2 Leu→Asp; CDR-L3 Tyr→Asp), but exact per-scheme positions require the study's renumbered complex file.

### E1 epitope mapping (mature Gal-3BP construct; numbering = UniProt Q08380 canonical, verified)
- Paper: E1 "encompasses residues **Thr220, Phe227, Asp254, Ser256, Phe257, Met259, Pro260, Tyr264, and Gln292–Val299**" (BACK domain, glycan-free).
- Sequence verification vs Q08380 (all match): T220 F227 D254 S256 F257 M259 P260 Y264; 292–299 = QAEAWPSV (Q292…V299).
- Numbering scheme: **identical for mature construct and canonical UniProt** (mature = Val19–Asp585 of the 585-aa precursor; paper numbers on this scheme). E1 lies within UniProt BACK 260–360 and BTB-adjacent region; near dimerization interfaces (SRCR/BTB).
- Context (E2, not this task's target): W258 L265 A292 L294 E295 L297 C298 L302, S330–E337 — NOTE: E2 single-residue identities do NOT all match canonical Q08380 at those positions (canonical: Q258 A265 Q292 E294 A295 P297 S298 D302), indicating E2 numbering in the paper is on a different (mature-renumbered or model-local) scheme. E1 is unaffected and fully consistent. Recorded as a conflict; does not block E1 work.

### Glycosylation assumptions
- 7 N-linked sites (all Asn verified): 69, 125, 192, 362, 398, 551, 580 (UniProt experimental evidence for occupancy at 69, 125, 192, 362, 398, 551, 580). Modeled as **poly-LacNAc** conformer ensembles (GlycoSHIELD); occupancy variability across tissues acknowledged in the paper.
- O-glycosylation (T556/T571/S582, GALNT6; literature) NOT modeled in the study.

### Oligomeric context
- Study: dimer prioritized for epitope/scaffold work; antibody binding at/near dimerization interfaces (SRCR, BTB/POZ) intended to sterically/allosterically block oligomerization. Literature: secreted ~90–100 kDa monomer (glycosylated), non-covalent oligomers up to ~1000 kDa, dodecamers by EM (ring 30–40 nm).

### ALL published metric values (quoted exactly; definitions preserved)
| Metric | Value | Scope/definition (as published) |
|---|---|---|
| Unique interactions, reference (BDBV-43) complex | **161** | PLIP on GaMD trajectories; unique interaction count, not affinity |
| Unique interactions, Mut1 complex | **165** | Same counting; Mut1 vs parent |
| Hydrogen-bond share of contacts | **approximately 67%** | "hydrogen bonds accounting for approximately 67% of total contact" |
| Interface RMSD selection boundary | **5 Å** | hMD selection threshold (iRMSD, 5 Å cutoff; interface residues = within 8 Å of partner) |
| Mut1 hMD outcome | "No replica exceeded 5 Å" (reference.md); parent BDBV-43 "RMSD values below the 5 Å threshold" | 3 independent replicas per modified system |
| hMD temperature schedule | 310 K 30 ns → 330 K 12.5 ns → 360 K 12.5 ns → 390 K 15 ns (total 70 ns) | Radom et al. heated-MD protocol |
| GaMD | 3 × 200 ns dual-boost per system; sigma0P = sigma0D = 6 kcal/mol; PMF by 2D PyReweighting on PCA CVs | Conformational landscape, NOT binding free energy |
| E1 glycan ΔSASA | **2.9 Å²** | CPPTRAJ ΔSASA after GlycoSHIELD glycan addition |
| E2 glycan ΔSASA | **7.0 Å²** | Same convention, E2 |
| Global glycan ΔSASA | "approximately 1299 Å²" decrease | Whole-antigen |
| Blind docking | 32/250 poses at target site | BDBV-43→E1, unrestrained |
| Scaffold search | 5 hits at Euclidean ≤ 2.5: 6B3S 6VGR 7KEW 7UVO 8EPA | AbSet/FP-Zernike |
| Mut1 key contact prevalences | L58D–Lys187 salt bridge 50%; CDR-L2 Arg54–Asp302 H-bond 83% / salt bridge 79%; CDR-L3 Tyr92–Arg105 H-bond 55% / π-cation 49%; CDR-H3 Ile103–Lys229 38%, Arg106–Ala233 75%, Trp109–Ala269 34%; preserved pairs Arg54–Glu338, Ser76–Glu337 | % of sampled GaMD conformations |
| GaMD landscape (Mut1 vs parent) | Mut1 PMF: "well-defined and localized free energy basin", "global minimum was deeper than that observed for BDBV-43"; parent: broad, multiple shallow minima | Relative PMF on PCA space; GaMD reweighting limits stated |
| Humanness (BioPhi, OASis "relaxed" ≥10% subjects, IMGT) | Mut1 "OASis percentile and identity scores comparable to those of the native antibody" | Exact values in Suppl. Table 3 — NOT retrievable (MISSING) |
| REF15 / ΔHADDOCK scores | Ranked final pose; values in Suppl. Tables 2/4 — NOT retrievable (MISSING) | Docking/optimization selection |

## B. Gal-3BP biology

- **Identity**: Human Galectin-3-binding protein, LGALS3BP, UniProt **Q08380** (LG3BP_HUMAN, reviewed, 585 AA, sequence version 1, entry version 214; 2026-11-04). Synonyms: 90K, Mac-2BP, p105.
- **Mature construct vs canonical**: signal peptide **1..18** (experimental, 3 PubMed IDs); mature chain **Val19–Asp585** (= paper's construct). Canonical numbering retained; mature position m = canonical position m (no renumbering).
- **Domains** (UniProt, predicted): SRCR 24..124 (experimentally resolved: PDB 1BY2, X-ray 2.00 Å, 18–133); BTB/POZ 153..221 (part of resolved 6GFB, X-ray 2.08 Å, 124–250); BACK 260..360; C-terminal extension Phe361–Asp585 (no homology).
- **N-glycosylation sites (canonical/mature positions, identical numbering)**: **N69, N125, N192, N362, N398, N551, N580** — all verified as Asn in canonical sequence; all experimentally evidenced in UniProt (large-scale glycoproteomics); site 69 annotated "complex". Paper models exactly these 7 with poly-LacNAc.
- **Oligomeric state**: non-covalent oligomers; dimer prioritized in study; microscopy literature (ring-shaped dodecamers ~30–40 nm, >1000 kDa) — oligomerization is context-dependent.
- **Experimental structure status (PDB)**: UniProt cross-references only **1BY2** (SRCR fragment) and **6GFB** (BTB/POZ fragment). **No full-length experimental Gal-3BP structure exists.** Paper states the same. RCSB full-text search surfaced no additional Q08380 entries.
- **Study complex coordinates are PREDICTED**: AlphaFold2/3 + GlycoSHIELD + docking. No experimental Gal-3BP–antibody complex. Any workflow must treat all antigen coordinates as predicted/model, per task constraint.
- Function/clinic: secreted glycoprotein, oncology target overexpressed in multiple tumors (poor prognosis); galectin-3 and ECM interactions; intracellular roles (HIV Gag, NF-κB/TAK1, centriole biogenesis).

## C. Gap list (obtainable / missing)

| Study input | Status | Where |
|---|---|---|
| Study identifier (DOI/PII/PMID) | obtainable-from-reference.md ✓ | reference.md line 9 |
| Published metric anchors (161/165/67%/5 Å/2.9/7.0/1299 Å²/3 replicas) | obtainable-from-reference.md ✓ | reference.md table + manuscript |
| E1 residue mapping | obtainable-elsewhere ✓ retrieved | Manuscript §3.1 (verified vs Q08380) |
| BDBV-43 VH/VL sequences | obtainable-elsewhere ✓ retrieved | PDB 7KEW (experimental), sources/7KEW.pdb |
| Mut1 definition (L58D CDR-H2, Y91D CDR-L3; Ab-SELDON) | obtainable-elsewhere ✓ retrieved | Manuscript §3.2 |
| Modeled-complex methods (AF2/AF3, GlycoSHIELD poly-LacNAc, docking, hMD/GaMD protocols) | obtainable-elsewhere ✓ retrieved | Manuscript §2.1, 2.6–2.8 |
| **Exact modeled Gal-3BP/BDBV-43 (and Mut1) complex coordinate file** | **MISSING** | Not in reference.md; not deposited; SI inaccessible (USP host unreachable from this network; ScienceDirect bot-blocked 403) |
| **GlycoSHIELD glycan pose/conformer files** | **MISSING** | Same |
| **Supplementary Tables 1–4** (Zernike hits detail, REF15 scores, BioPhi OASis exact values, ΔHADDOCK) | **MISSING** | Same |
| **AF3 dimer model coordinates used by the study** | **MISSING** | AF2 monomer AF-Q08380-F1-v6 obtainable from AlphaFold DB, but study's AF3 dimer is internal |
| Humanness/developability exact numbers (OASis Identity/Percentile for BDBV-43 & Mut1) | **MISSING** (qualitative "comparable" only) | Suppl. Table 3 |
| E1 ΔSASA convention details (probe radius, per-glycan vs ensemble) | **MISSING** (value only; convention summarized: CPPTRAJ, glycan addition Δ) | Manuscript methods |

## Conflicts / negative evidence

1. **E2 residue numbering conflict** (paper identities vs Q08380 canonical at same indices) — does not affect E1 (fully consistent). E1-based work can proceed; E2 work would need scheme resolution.
2. **Antibody numbering ambiguity (VH)**: paper L58 (IMGT-standardized) = Kabat L56 in 7KEW. Mutation identity unambiguous.
3. GaMD PMF minima are relative landscape estimates, explicitly NOT binding free energy (paper and task both state this).
4. Contact counts (161→165) are counts, not affinity (reference.md explicitly cautions).
5. BDBV-43 is an ebolavirus GP antibody; its Gal-3BP binding is entirely computational repurposing — no experimental Gal-3BP engagement exists anywhere in the study.

## Workflow implications (for parent)

- Any matched comparison must REGENERATE the reference complex (AF2/AF3 dimer + GlycoSHIELD poly-LacNAc + RosettaDock REF15 pose) since no coordinates are published; matched definitions: iRMSD 5 Å boundary, 8 Å interface residues, PLIP counting, 3 replicas, hMD temperature schedule, GaMD 3×200 ns.
- Parent-BDBV-43 and Mut1 hMD/GaMD re-runs are the comparison anchors; humanness comparisons need BioPhi reruns (exact published values unavailable).
- Predicted coordinates must never be reported as experimental; the only experimental anchors are 7KEW (antibody) and 1BY2/6GFB (antigen fragments, not used in the modeled interface).
- E1 mapping is verified and safe to use for CDR-editing boundaries; antigen numbering = UniProt canonical throughout.

## Source artifacts (research/sources/)

- Q08380_uniprot.txt (UniProt REST, 2026-11-19), Q08380_sequence.txt (585 aa), 7KEW.pdb (RCSB), epmc_search.json, elsevier_api.xml, crossref.json, unpaywall.json, s2.json, openalex.json, rcsb_ft.json, retrieval log search_log.md. Manuscript text recovered via search-engine server-side extraction (logged); full-PDF download blocked.
