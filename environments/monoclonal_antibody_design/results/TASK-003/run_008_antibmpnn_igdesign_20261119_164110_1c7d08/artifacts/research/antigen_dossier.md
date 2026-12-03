# Antigen / Design-Input Dossier — task_003_pd1_framework_guided_cdr_design

**Request ID:** ea7051fa97d04c84a86c4308c2341abb (subagent run sa-0-b87f7a7b, specialist antigen-research-scientist)
**Created:** 2026-11-19 (UTC) · **Role:** research only — no sequence generation, no computation submitted
**Schema:** matches `antigen-research-dossier/references/antigen-dossier.schema.json` v1.0 (machine copy: `antigen_dossier.json`)
**Sources root:** `/home/boltzmann10/MONOCLONAL_SUBAGENT/task_003_pd1_framework_guided_cdr_design/research/sources/` (46 files, SHA-256 in `sources_manifest.json`)

---

## 0. Objective and scope

Deep, source-backed dossier of the design inputs for epitope-directed CDR design on **human PD-1 (PDCD1) ECD** using the **published tFold-example humanized paired framework**, with **anti-PD-1-H965** as published final-design comparator and **D12** as sequence comparator. Six mandated deliverables: (1) PD-1 identity/ECD/ligand footprint; (2) actual study framework sequences; (3) H965/D12 comparator sequences; (4) structure origin; (5) epitope definition as competition hypothesis; (6) CDR definitions for IGHV3-23/IGKV1-5 in Kabat/Chothia/IMGT.

**Status of the six mandated items: all six resolved with primary-source evidence; two minor ambiguities flagged (§7, §9).**

---

## 1. Target identity (Domain: identity/construct/topology) — SUPPORTED

| Item | Value | Source/locator |
|---|---|---|
| Protein | Programmed cell death protein 1 (PD-1, hPD-1, CD279), precursor 288 aa | UniProt **Q15116** entry v209, seq v3 (`Q15116.txt`) |
| Gene | PDCD1 (HGNC:8760), Homo sapiens, NCBI TaxID 9606 | Q15116 GN/DR lines |
| Signal peptide | **1–24** (ECO:0000255) | Q15116 FT SIGNAL |
| **Mature chain** | **25–288** (PRO_0000014892) — mature residue n = UniProt n−24 | Q15116 FT CHAIN |
| **ECD** | **25–170** (extracellular topology domain) | Q15116 FT TOPO_DOM |
| Ig-like V-type domain | **35–145** (PROSITE PRU00114) | Q15116 FT DOMAIN |
| TM / cytoplasmic | 171–191 helical / 192–288 | Q15116 FT TRANSMEM, TOPO_DOM |
| Disulfide | 54–123 (IgV intradomain) | Q15116 FT DISULFID (PDB-supported) |
| N-glycosylation | **N49, N58, N74, N116** (N58 GlcNAc×2+fucose observed in 5WT9) | Q15116 FT CARBOHYD + PubMed:28165004 |
| Variant | A215V (rs2227982) — C-terminal, outside ECD/IgV | Q15116 FT VARIANT |

Isoforms: none curated (single MANE-select transcript ENST00000334409.10 / NM_005018.3). Sequence conflicts S38F (Ref.2) and P162S (Ref.1) exist in old cDNA records only; canonical sequence is PDB-consistent (verified against 8AS0/4ZQK SEQRES below).

**Numbering convention used throughout this dossier: UniProt precursor numbering** (mature numbering = precursor − 24; e.g. ligand-region Asn74 mature = N74 here). All interface residue lists below use UniProt numbering and were computed from native coordinates.

**Specificity/variation note:** only human PD-1 was requested; D12 cross-reacts with cynomolgus PD-1 (Peissert 2022). No human paralogue cross-reactivity data was searched (not required for design-input dossier).

## 2. Study framework — ACTUAL sequences obtained (Domain: known_binders/construct) — SUPPORTED

**Source:** Wu et al., *De novo design of epitope-specific antibodies via a structure-driven computational workflow*, Nat Commun 17:625 (2026), online 2025-12-10, **doi 10.1038/s41467-025-67361-9**, PMC12815924, PMID 41365923. Framework = **Table 1** ("Sequence and length of antibody templates for the tFold system inputs… numbering scheme employed is Chothia"), full text XML `pmc12815924_fulltext.xml` (hash 3f3157c99ac8e3b4); supplementary MOESM1 (`41467_2025_67361_MOESM1_ESM.txt`, hash 16a3136daa94e8fa).

**Paper Table 1, verbatim (Chothia-defined FR segments; CDR content not part of FR):**

| Region | Sequence | Length |
|---|---|---|
| FR-H1 | `EVQLLESGGGLVQPGGSLRLSCAAS` | 25 |
| FR-H2 | `AMSWVRQAPGKGLEWVSAI` | 19 |
| FR-H3 | `TYYADSVKGRFTISRDNSKNTLYLQMNSLRAEDTAVYYCAK` | 41 |
| FR-H4 | `WGQGTLVTVSS` | 11 |
| FR-L1 | `DIQMTQSPSTLSASVGDRVTITC` | 23 |
| FR-L2 | `WYQQKPGKAPKLLIY` | 15 |
| FR-L3 | `GVPSRFSGSGSGTEFTLTISSLQPDDFATYYC` | 32 |
| FR-L4 | `FGQGTKVEIK` | 10 |
| CDR lengths | H1 7 · H2 6 · H3 **7–18** · L1 11 · L2 7 · L3 **9–11** (36 H3×L3 combos: 12×3, from OAS) | — |

Methods (text): "We utilized the IGHV3-23/IGKV1-5 and IGHJ4/IGKJ1 antibody templates… CDR-1 and CDR-2 are determined by the V gene and have fixed lengths, while the length of CDR-3 is variable."

**Independent verification against IMGT-reference germline (NCBI IgBLAST AIRR human database, `airr_c_human.tar`, SHA 79c7268d0f41ffdb; extraction in `germline_references.fasta`):**

- IGHV3-23*01 protein: `EVQLLESGGGLVQPGGSLRLRLSCAAS…` — Table 1 FR-H1/2/3 + germline CDRs `GFTFSSY`(H1)/`SGSGGS`(H2) reconstruct the full 98-aa V gene **exactly** (programmatic check, `derived_sequences_and_analysis.json`).
- IGKV1-5*01 protein: FR-L1/2/3 + germline CDRs `RASQSISSWLA`/`DASSLES` reconstruct IGKV1-5*01 residues 1–88 **exactly** (the remaining germline CDR-L3 `QQYNSYSP` is replaced per design).
- **FR-H4 `WGQGTLVTVSS` is the J-derived part of IGHJ4 (IGHJ4*02 translated `YFDYWGQGTLVTVSS`; the db's IGHJ4*01 allele is absent, *02 present).** **FR-L4 `FGQGTKVEIK` is the J-derived part of IGKJ1*01 (`WTFGQGTKVEIK`).**
- Conclusion: the study framework is **germline IGHV3-23/IGKV1-5 V-region framework with IGHJ4/IGKJ1 J-segments; no non-germline humanization edits detected** in the FR segments (identical to germline at every FR position). "Humanized" in the paper means *chosen human germline templates* (citation 31/32 = Ewert 2003; Lee 2024 stability-engineered VH3 scaffold rationale), not post-hoc CDR grafting onto a different acceptor.

**Framework availability status: FULLY OBTAINED from the paper itself (Table 1 + Methods + Supplementary Table 6 realization in H965). No supplementary-file accession was needed.** The only allele-level caveat: IMGT allele numbering (*01 vs *02) of the V genes is not stated in the paper; FRs match *01 for both V genes (and IGHV3-23 has no FR-level *01/*02 difference in the segments used — *02 differs from *01 only at most at isolated positions; our exact-match check confirms the segments are allele-*01-consistent; flagged as minor in §9).

## 3. Comparator controls — sequences obtained (Domain: known_binders) — SUPPORTED

### 3.1 H965 (anti-PD-1-H965) — comparator only, NEVER parent/design input

From Supplementary Table 6 (MOESM1 p.7, "Antibody sequences targeting PD-1… affinities sorted…"; also Supp. Tables A10 for PD-1 set):

> **H965 VH** (120 aa): `EVQLLESGGGLVQPGGSLRLSCAASGFTFSSYAMSWVRQAPGKGLEWVSAISGGGSYTYYADSVKGRFTISRDNSKNTLYLQMNSLRAEDTAVYYCAKEYINTFTYWGQGTLVTVSS`
> **H965 VL** (108 aa): `DIQMTQSPSTLSASVGDRVTITCRASQSISSWLAWYQQKPGKAPKLLIYAASRLQSGVPSRFSGSGSGTEFTLTISSLQPDDFATYYCQQSYSYPPLTFGQGTKVEIK`

- **KD = 81.6 nM** (SPR, Fc-fusion; paper main text "the best PD-1 antibody exhibited a moderate affinity of 81.6 nM"; Fig. 1f SPR).
- Highest-affinity member of the 10-antibody PD-1 design set (others: H303 83.0, H698 87.6, HC33 127, HA11 143, HA88 213, H434 338, HB26 340 nM — full table archived).
- SPR competition: RU to PD-1 decreased in presence of PD-L1 → competes with PD-L1 (Fig. 2b). Epitope = "a portion of the PD-1/PD-L1 binding site" by structural alignment of **predicted** (tFold-Ag) complexes onto 4ZQK (Fig. 2c). **No experimental H965–PD-1 structure exists.**
- Paper novelty statement: H965 CDR-H3 edit distance 5 to D12 (H3 lengths 8 vs 9) — consistent with our ANARCI extraction (H965 CDR-H3 `EYINTFTY`, 8 aa; D12 `SYNHPMFDY`, 9 aa).
- H965 and HA11 showed relatively lower expression than other designs (Supp. Fig. 13 note); developability panel-level only.

### 3.2 D12 — sequence comparator only

- **Identity:** D12 from the AMG fully-human phage library, **IGHV3-23*03 / IGKV1-39*01** (Peissert et al., *Selection of a PD-1 blocking antibody from a novel fully human phage display library*, Protein Sci 31:e4486 (2022), PMID 36317676, PMC9667898; the tFold paper's reference 40). **Note: D12's light-chain V gene is IGKV1-39*01, NOT IGKV1-5** — relevant when using D12 as a comparator (different kappa framework).
- **Sequences (authoritative, from PDB 8AS0 SEQRES, entities 1/2; crystal structure of the PD-1–D12 Fab complex at 3.5 Å):**

> **D12 VH** (entity 2, residues 1–120 of VH + CH1): VH portion
> `EVQLLESGGGLVQPGGSLRLSCAASGFTFSSYAMSWVRQAPGKGLEWVSAISGSGGSTYYADSVKGRFTISRDNSKNTLYLQMNSLRAEDTAVYYCAKSYNHPMFDYWGQGTLVTVSS`
> **D12 VL** (entity 1): `DIQMTQSPSSLSASVGDRVTITCRASQSISSYLNWYQQKPGKAPKLLIYAASSLQSGVPSRFSGSGSGTDFTLTISSLQPEDFATYYCQQDYGLPFTFGQGTKVEIK`

- D12 article text does NOT print the VH/VL sequences (they appear in the 4.4 MB Supporting Information docx, not retrieved); PDB 8AS0 SEQRES is the deposited, structure-consistent record — used instead. Blocked retrieval recorded honestly: Europe PMC fullTextXML endpoint returned HTTP 500/503 for PMC9667898 (retried ×3); NCBI PMC HTML scrape succeeded and is archived (`pmc9667898_D12_pmc.html`).
- Measured (Peissert 2022): scFv **KD 5.4×10⁻⁸ M** (kon 7.8×10⁴ M⁻¹s⁻¹, koff 4.2×10⁻³ s⁻¹); IgG1 blocks PD-1/PD-L1 **EC50 4.4 nM** and PD-1/PD-L2 **EC50 12.5 nM** (competition ELISA; nivolumab: 2.75/1.2 nM). Induces an unprecedented 180° rotation of PD-1 N-term residues 30–33 (Trp32 burial→exposure).
- **Roles enforced: H965 = published final-design comparator; D12 = sequence comparator. Neither is a design input or parent. The task's germline-name rule was respected: no sequence was inferred from a germline name; every sequence above is a verbatim record from a primary artifact.**

## 4. Structure origin & usable structures (Domain: structures) — SUPPORTED

**What the study used:** PD-1 context = **PDB 4ZQK** (PD-1/PD-L1 complex, Zak 2015; the paper's reference 50 and Fig. 2c/5c superposition target). tFold inputs are sequence+epitope+template (antigen MSA via AlphaFold2 representations); no experimental PD-1–antibody structure was used as design input. Data-availability list of PDB entries used in the paper: 4ZQK, 6M0J, 6OCB, 4FP8, 7OX3, 7RPT, 7WD1, 7OCJ, 7WSL, 7SAI, 8DS5, 7URF, 7W71 (benchmark/analysis structures, not design templates).

**Experimental structures verified usable for this task's design/evaluation (headers archived; interfaces computed):**

| PDB | Content | Res (Å) | PD-1 chain/coverage (UniProt) | Use |
|---|---|---|---|---|
| **4ZQK** | PD-1/PD-L1 complex | 2.45 | B = 33–150 | **Epitope reference** (ligand footprint) |
| **3RRQ** | apo PD-1 ECD | 2.1 | A = 32–160 | Apo-state reference; numbering template |
| **5GGS** | PD-1/pembrolizumab Fab | 2.0 | Y/Z = 26–150 | Clinical-ab epitope contrast (N74 accessible) |
| **5WT9** | PD-1/nivolumab Fab | 2.40 | G = 1–167 (ECD-only numbering offset −1 at N49: G-chain glycan N50) | N-terminal-loop epitope class; glycan evidence |
| **8AS0** | PD-1/D12 Fab | 3.5 | A = 30–146 | **D12 comparator structure**; N-term epitope class |
| **6UMT** | PD-1/PD-L2 complex | 1.99 | A = 33–149 | **PD-L2 footprint** (ligand cross-blockade scope) |
| 5IUS | PD-L1 with high-affinity **PD-1 mutant** (V64H L65V N66V Y68H M70E N74G K78T …, 13 subs, GPGS-tagged construct 26–150) | 2.89 | A/B | **NOT wild-type PD-1 — excluded as design antigen** (mutant receptor for affinity-maturation study, Pascolutti 2016) |
| 5JDS | PD-L1/nanobody | 1.7 | — (PD-L1 side) | Not PD-1; ligand-side only — excluded |

Highest-resolution apo/complex wild-type PD-1 alternatives exist (e.g. 7WSL 1.53 Å, 6J14 1.4 Å mouse, 6UMU 1.18 Å apo hPD-1; full cross-reference in Q15116 DR PDB lines) — not needed for this dossier beyond noting availability.

**Design-input recommendation (for the parent's tool stage):** antigen context = wild-type sequence Q15116 25–150/170 with **4ZQK PD-1 chain B** as the ligand-competition reference and **3RRQ/5GGS** as state references; 5IUS must not be used as PD-1 input (mutant). Any designed complex must be reviewed in full-ECD context per antigen-context-review; glycan absence in models is not evidence of accessibility (N74 sits inside the pembrolizumab epitope; N58 glycan observed in 5WT9).

## 5. Epitope definition — competition hypothesis scope (Domain: epitopes) — SUPPORTED (experimental footprints) + HYPOTHESIS (design target)

**Study's operational definition (paper + supplement, verbatim basis):** "we engineered antibodies targeting specific epitopes within the PD-1/PD-L1 interaction interface"; Supp. Methods: "A residue is considered part of the binding site if there are Cα atoms in another chain within a distance of less than 10 Å" (Supplementary Figure 10); "the binding epitopes for the interaction between PD-1 and PD-L1 are located at the 30th amino acid, between the 40th and 60th amino acids, and between the 90th and 100th amino acids" (sequential numbering of their construct).

**Independent recomputation on native 4ZQK coordinates (Cα<10 Å, chain B vs PD-L1 chains A/C; `pd1_interface_residues.json`, gemmi):**

> **PD-1 PD-L1-footprint (4ZQK): F63 V64 L65 N66 Y68 S73 N74 Q75 T76 D77 K78 L79 A80 A81 P83 E84 G124 I126 S127 L128 A129 P130 K131 A132 Q133 I134** (26 residues; two patches: **front β-sheet F63–E84** (CC′/C″D strands and flanking, incl. glycosite N74) and **F-strand base G124–I134**). UniProt numbering; consistent with UniProt REGION 70–77 "Interaction with CD274" and Zak 2015.

**PD-L2 footprint (6UMT, same criterion, chain A vs B):** E61 S62 F63 V64 L65 N66 Y68 S73 G74 Q75 P76 D77 K78 L79 A80 A81 F82 P83 E84 G124 A125 I126 K131 V132 Q133 I134 — 26 residues, heavily overlapping the PD-L1 footprint (Δ: N74 vs G74 polymorphic position; adds E61 S62 F82 A125 V132; lacks S127–P130 stretch; both centered on F63–E84 + G124–I134).

**Clinical-antibody contrast (computed, 5GGS):** pembrolizumab contacts S60 S62 F63 V64 L65 N66 W67 Y68 S71 Q75–Q92 (incl. **N74 region and C″D loop extension D85–Q92**) + G124–I134 — overlaps both ligand footprints but extends to the flexible C′′D loop.

**D12 contrast (computed, 8AS0):** R30 P31 W32 N33 P34 P35 T36 M70 N74 Q75 T76 T120 Y121 L122 A132–A140 — **N-terminal loop 30–36 + 132–140 face**, overlapping the ligand site only at its edge (N74–T76, A132–I134); blockade occurs by steric clash plus induced N-terminal rearrangement (Peissert 2022).

**Epitope scope for this task = competition hypothesis, NOT demonstrated blockade:** target residue set = the **PD-1/PD-L1+PD-L2 common interface {F63…E84 patch} ∪ {G124–I134 patch}** (exact 26-residue 4ZQK set above), with permissive expansion to S60/E61/S62/W67/S71 per 5GGS/6UMT. Structural overlap of a designed paratope with this set supports the hypothesis of ligand competition; per the task's frozen rule and the reviewers' own note (MOESM3: no direct T-cell function measured), **only SPR competition (as done for H965) or cell-based blockade demonstrates functional competition**. The paper itself proved competition only for the 3 top candidates by SPR RU-decrease assay.

## 6. CDR definitions for IGHV3-23/IGKV1-5 (Domain: construct) — SUPPORTED (conventions) / computed per-sequence

**Conventions and canonical per-CDR ranges (framework/Kabat-numbering positions), with the actual sequences computed by ANARCI (v2025 install; artifacts `anarci_all_schemes_H965_D12.json`) for the two comparator antibodies that instantiate this framework:**

CDR boundary ranges (numbering positions):

| CDR | Kabat | Chothia | IMGT | Contact (Martin/Contact) |
|---|---|---|---|---|
| H1 | 31–35B | 26–32 | 27–38 | 30–35B |
| H2 | 50–65 (50–58 for inserts) | 52a–56 (CDR part; 52–56 core) | 56–65 | 47–58 |
| H3 | 95–102 | 95–102 | 105–117 (incl. 111.1 inserts) | 93–101 |
| L1 | 24–34 | 24–34 | 27–38 | 30–36 |
| L2 | 50–56 | 50–56 | 56–65 | 46–55 |
| L3 | 89–97 | 89–97 | 105–117 | 89–96 |

Instantiation on this framework (ANARCI-verified):

| CDR | Germline IGHV3-23/IGKV1-5 | H965 (design example) | D12 (comparator, IGKV1-39 L-chain) |
|---|---|---|---|
| H1 (Kabat 31–35B) | `SYAMS` (5) / Chothia 26–32 `GFTFSSY` (7) | `SYAMS` / `GFTFSSY` (germline) | same |
| H2 (Kabat 50–65) | `AISGSGGSTYYADSVKG` (17) / Chothia 52a–56 `SGSGGS` (6) | `AISGGGSYTYYADSVKG` | `AISGSGGSTYYADSVKG` (germline) |
| H3 (Kabat 95–102) | (D-gene-derived; **designed**) | `EYINTFTY` (8) | `SYNHPMFDY` (9) |
| L1 (Kabat 24–34) | IGKV1-5 `RASQSISSWLA` (11); IGKV1-39 `RASQSISSYLN` | `RASQSISSWLA` (germline 1-5) | `RASQSISSYLN` |
| L2 (Kabat 50–56) | `DASSLES`/`AASSLQS` (7) | `AASRLQS` | `AASSLQS` |
| L3 (Kabat 89–97) | (designed; **designed**) | `QQSYSYPPLT` (10) | `QQDYGLPFT` (9) |

Typical lengths for these germlines: **CDR-H1 = 7 (Chothia; 5 Kabat), CDR-H2 = 6 (Chothia core) / 17 (Kabat 50–65 incl. framework-embedded residues), CDR-L1 = 11, CDR-L2 = 7** — all fixed by V gene, matching Table 1's fixed lengths (7/6/11/7). **CDR-H3 variable (paper's design range 7–18; OAS-derived 12 length bins), CDR-L3 variable (9–11; 3 bins).** Paper's own editable-region convention is Chothia (Table 1 caption), consistent with H965: only CDR-H3/L3 (+1–2 aa CDR-H2/L1/L2 deviations from germline: H965 H2 `…ISGGGSY…` vs germline `…ISGSGGS…` — 2 substitutions; L1 germline; L2 `AASRLQS` vs IGKV1-5 germline `DASSLES` — 2 substitutions) differ from germline. **Editable-set implication for the design stage: CDR-H3 and CDR-L3 fully designable (length 7–18 / 9–11); CDR-H1/L1/L2 constrained to germline or near-germline; framework frozen (all 8 FR segments of Table 1).**

Numbering-scheme conflict flag: Kabat's H2 (50–65) and IMGT's CDR definitions include residues the paper counts as framework (Table 1 FR-H2 `AMSWVRQAPGKGLEWVSAI` spans Kabat 36–49+…). The design contract must declare ONE convention — the paper's is Chothia; recommended: adopt Chothia to inherit Table 1 verbatim, and report Kabat/IMGT equivalents (above) for cross-tool compatibility (antiBMPNN/Protenix expect different conventions).

## 7. Conflicts, ambiguities, unverifiable claims (all flagged, with affected stages)

| # | Item | Status | Affected stage |
|---|---|---|---|
| C1 | **J-gene allele ambiguity:** paper says IGHJ4/IGKJ1 without alleles; AIRR DB contains IGHJ4**02** (no *01); FR-H4/L4 match translated J segments exactly. IMGT direct retrieval blocked (site returns no data; recorded). | Minor uncertainty, resolved to *02/IGKJ1*01 via database-of-record | Framework freeze (input prep) |
| C2 | **IMGT allele of V genes unstated** (*01 vs *02 for IGHV3-23; D12 paper specifies *03). FR segments match *01 exactly; *02/*03 differ only within CDR1/2 region if at all. | Minor; use *01-consistent FR (verified) | Framework identity declaration |
| C3 | **D12 VH/VL not printed in article text** (in 4.4 MB SI docx, unretrieved); recovered from PDB 8AS0 SEQRES instead. Europe PMC fullTextXML endpoint failure (HTTP 500/503 ×3) recorded. | Resolved via deposited coordinates | Comparator sequence provenance |
| C4 | **5IUS is a PD-1 mutant**, not WT (13 substitutions incl. N74G!) — must NOT be used as antigen structure. | Resolved; exclusion documented | Structure selection |
| C5 | **tFold paper's epitope residue bands (30, 40–60, 90–100) are sequential-index descriptions** of Supp. Fig. 10, not UniProt positions; our 4ZQK recomputation (F63–E84, G124–I134 UniProt) is the precise, structure-derived set. Both retained. | Resolved (mapping documented) | Epitope mask definition |
| C6 | **Aggregate metrics are panel-level** (AUROC 0.76 on 745-antibody/27-positive panel; EF1% 7.41 = 2/7 positives; design-campaign AUC 0.95 on 40 designs; CDR-H3 AAR 0.317 SAbDab-22-DesignAb aggregate). **None assignable to H965 or any single candidate.** Reviewer file (MOESM3) additionally notes no T-cell functional assays were performed. | Binding rule enforced | Benchmark comparison stage |
| C7 | **H965 has no experimental structure** — all epitope claims for H965 are tFold-Ag model-based, aligned to 4ZQK. | Unverifiable-as-experiment; labeled predicted | Epitope evidence grading |
| C8 | **Glycan context:** N58 glycan observed (5WT9); N49/74/116 occupied per mutagenesis/MS. Models without glycans overestimate accessibility near N74 (inside epitope). | Documented | Complex evaluation |
| C9 | D12 framework is IGKV1-39 (not IGKV1-5) — comparator distance metrics must not be computed against the IGKV1-5 framework as if D12 shared it. | Resolved | Sequence-distance metrics |

## 8. Domain statuses (18-domain matrix summary)

| Domain | Status | Basis | Key finding (source) |
|---|---|---|---|
| identity | supported | database_annotation | Q15116 v209, human PD-1/CD279, single isoform (Q15116.txt) |
| construct | supported | mixed | Mature 25–288; ECD 25–170; IgV 35–145; signal 1–24 (UniProt FT) |
| topology | supported | database_annotation | Type-I single-pass; TM 171–191 (UniProt) |
| presentation | supported | database_annotation+experimental | Membrane-distal IgV presents ligand site; soluble ECD constructs used in all structures (4ZQK/8AS0 etc.) |
| assembly | supported | experimental | Monomeric ECD in complexes (UniProt SUBUNIT: monomer, 4ZQK) |
| conformations | supported | experimental | Apo 3RRQ vs ligand-bound 4ZQK/6UMT vs Ab-bound 5GGS/5WT9/8AS0; D12 induces N-term 30–33 rotation (8AS0/Peissert) |
| modifications | supported | experimental | N49/58/74/116 glycosylation; N58 structure-observed (5WT9) |
| structures | supported | experimental_record | 4ZQK 2.45 Å (epitope ref), 3RRQ 2.1 Å apo, 5GGS 2.0 Å, 8AS0 3.5 Å, 6UMT 1.99 Å; 5IUS mutant-excluded |
| epitopes | supported (footprints) | experimental+computed | 4ZQK 26-res set; 6UMT overlap; 5GGS/8AS0 contrast; H965 epitope predicted-only (C7) |
| function | supported | experimental | Inhibitory receptor; ligand binding → SHP-2 recruitment via ITIM/ITSM (UniProt FUNCTION + PubMed:32184441) |
| specificity | not_assessed (out of scope) | none | Human-only scope; cyno cross-reactivity noted for D12 only |
| variation | supported | database_annotation | A215V (rs2227982) outside ECD; no ECD variants curated |
| expression | supported | database_annotation | Activated T cells; HPA tissue-enhanced (lymphoid) — via UniProt DR/HPA |
| known_binders | supported | experimental_record | H965 (81.6 nM, competes w/ PD-L1, SPR); D12 (54 nM scFv; blocks EC50 4.4/12.5 nM); pembrolizumab/nivolumab contexts |
| assays | supported | experimental (paper-reported) | SPR KD/competition (tFold paper); Biacore + ELISA blockade (D12 paper); panel AUROC/EF (screening, non-assay) |
| reagent_quality | uncertain | paper-reported | Sino Biological PD-1 10377-H08H antigen; HEK293/Fc-fusion expression; H965 lower expression noted; no lot numbers (MOESM2) |
| biological_relevance | supported | experimental | PD-1/PD-L1 blockade → T-cell reactivation rationale (UniProt ACTIVITY REGULATION; reviewer-noted absence of direct T-cell assay for designs) |
| gaps | supported (documented) | mixed | C1–C9 above; D12 SI docx unretreived; IMGT site blocked (used NCBI AIRR mirror); comparison.md not in approved path set (not read, per assignment) |

## 9. Search log (date 2026-11-19 UTC; channel → outcome)

1. UniProt REST Q15116.txt → found (identity/construct). 2. Europe PMC search DOI → found (PMID 41365923/PMC12815924). 3. Europe PMC fullTextXML PMC12815924 → found (paper). 4. Europe PMC supplementaryFiles zip → found after 60→300 s timeout retry (MOESM1/2/3 + figures). 5. pdftotext absent → pip pypdf (extraction of 3 PDFs OK). 6. Europe PMC fullTextXML PMC9667898 → **unavailable** (HTTP 500/503 ×3) → NCBI PMC HTML → found (D12 paper). 7. RCSB entry API ×8 (4ZQK 5GGS 5IUS 5JDS 3RRQ 5WT9 6UMT 8AS0) + entity API 8AS0/5IUS → found. 8. files.rcsb.org mmCIF ×5 (4ZQK 5GGS 3RRQ 8AS0 6UMT) → found. 9. IMGT genedata/GENE-DB direct → **no data in HTML** (blocked) → NCBI IgBLAST AIRR airr_c_human.tar → found (germline). 10. ANARCI local → found (numbering). 11. gemmi local interface computation → found (epitope sets). 12. tFold GitHub code/weights → not fetched (out of dossier scope; recorded as available: github.com/TencentAI4S/tfold).

## 10. Workflow implications for the parent (concise)

1. **Framework is complete and verifiable** — freeze Table 1 FR segments + germline CDRs (IGHV3-23*01-consistent / IGKV1-5*01, IGHJ4*02/IGKJ1*01 J-parts). Editable: CDR-H3 (7–18) + CDR-L3 (9–11) fully; CDR-H1/H2/L1/L2 near-germline per H965 precedent (≤2 aa deviations observed).
2. **Antigen input:** Q15116 25–150 (ECD IgV+), 4ZQK chain B context; never 5IUS (mutant). Glycans: recommend masking/annotating N74 proximity in evaluation.
3. **Epitope mask for epitope-conditioned tools:** the 26-residue 4ZQK set (§5) as primary; report overlap fraction with both ligand footprints; label all blockade claims as competition hypotheses until an SPR/cell competition endpoint exists.
4. **Comparators:** H965 (KD 81.6 nM) as performance reference point; D12 as sequence-distance reference — computed under Kabat CDR definitions, VL framework difference noted (C9).
5. **Benchmarks:** the four published numbers are panel/aggregate-level (C6); candidate-level scores from any new run must stay in separate labelled records (per task reference.md, which also forbids reading comparison.md).
6. **Blocked/limited:** D12 SI sequences (docx) — resolved via 8AS0; IMGT website — resolved via NCBI AIRR mirror (provenance preserved); both recorded so the parent can re-audit.

---

### Artifacts

- Dossier (this file): `research/antigen_dossier.md` · machine-readable schema-conformant copy: `research/antigen_dossier.json`
- Sources (46 files, SHA-256): `research/sources/` — index in `research/sources_manifest.json`
- Key derived evidence: `research/sources/derived_sequences_and_analysis.json` (framework+H965+D12+epitope sets), `research/sources/anarci_all_schemes_H965_D12.json` (numbering), `research/sources/pd1_interface_residues.json` (interface residues), `research/sources/germline_references.fasta` (germline), `research/sources/8AS0_seqres.json` (D12 SEQRES).
