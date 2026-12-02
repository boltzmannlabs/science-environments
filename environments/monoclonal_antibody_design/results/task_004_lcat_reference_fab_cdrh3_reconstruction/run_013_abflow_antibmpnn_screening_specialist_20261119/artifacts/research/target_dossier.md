# Target Dossier — Human LCAT / PDB 5BV7 Reference Fab CDR-H3 Reconstruction

**Task:** `task_004_lcat_reference_fab_cdrh3_reconstruction` (Phase 1: research/ranking only)
**Phase scope:** This dossier is a research artifact. No generation/evaluation job was submitted; no masked-input bytes, native CDR-H3 sequence, loop coordinates or native complex pose were accessed in this phase.
**Compiled:** 2026-11-19 (UTC). Evidence labels used throughout: **[VERIFIED]** (confirmed against an external retrieved primary/authoritative source this session), **[INTERNALLY-CONSISTENT]** (stated in the frozen task files, self-consistent, not independently re-derived), **[UNVERIFIED]** (could not be checked with available retrieval; see §7).

---

## 1. Target Identity

- **Protein:** Human lecithin–cholesterol acyltransferase (LCAT; phosphatidylcholine–sterol O-acyltransferase). **[VERIFIED]** UniProtKB/Swiss-Prot **P04180**; gene ENSG00000213398 (UniProt annotation as rendered by Human Protein Atlas and GeneCards, retrieved 2026-11-19; direct UniProt page fetch unavailable in this session — see §7).
- **Function / native context:** Central extracellular enzyme of plasma lipoprotein metabolism; synthesized mainly in liver, secreted into plasma; converts cholesterol + phosphatidylcholine → cholesteryl esters + lysophosphatidylcholine on HDL/LDL surfaces; required for remodeling HDL into spherical particles; activated by APOA1; loss-of-function variants cause LCAT deficiency (MIM 245900) and fish-eye disease (MIM 136120). **[VERIFIED]** (UniProt function text via Protein Atlas/GeneCards retrieval, 2026-11-19). LCAT is membrane-associated on lipoprotein surfaces (5BV7 flagged "Membrane Protein: Yes OPM" in RCSB). **[VERIFIED]**
- **Reference antibody:** An **AGONISTIC** anti-LCAT Fab. The primary citation (Gunawardane et al., *J Biol Chem* 291:2799–2811, 2016; PubMed 26644477; DOI 10.1074/jbc.M115.672790) reports human antibodies that bind and **agonize** circulating LCAT — i.e., they *enhance* the enzyme's activity rather than block it. **[VERIFIED]** (RCSB primary-citation metadata + PubMed abstract retrieved 2026-11-19).
- **What agonism means for interpretation:** The therapeutic mechanism of the reference Fab is enzymatic *activation* of LCAT on HDL. The benchmark objective here is only **CDR-H3 sequence/structure reconstruction** of a public reference. **Reconstruction accuracy (AAR/CAAR/RMSD/TM-score/lDDT/DockQ) does not establish improved LCAT binding, and certainly does not establish agonist activity** — no activity assay exists in this computational task. High recovery metrics on a public, possibly training-seen reference also do not demonstrate novel design capability (see §5). The frozen task file states this explicitly ("Reconstruction accuracy does not establish improved LCAT binding or agonist activity"). **[INTERNALLY-CONSISTENT + VERIFIED mechanism]**

## 2. Construct vs Wild-Type

- **Deposited construct:** Human LCAT with **L4F and N5D substitutions** relative to wild-type LCAT. The RCSB entry title is literally "Crystal structure of human LCAT (L4F, N5D) in complex with Fab of an agonistic antibody", and the entry carries "Mutation(s): Yes". **[VERIFIED]** (RCSB 5BV7 title/metadata, retrieved 2026-11-19). The frozen task spec independently declares "deposited L4F/N5D construct" as the reference exposure statement. **[INTERNALLY-CONSISTENT]**
- **Implications for downstream stages:**
  - Preserve the deposited substitutions in any antigen sequence/structure used for conditioning or comparison; do not silently "correct" them to WT.
  - Distinguish this construct from WT LCAT (UniProt P04180 canonical) in every sequence/structure comparison; a WT-vs-construct mismatch at positions 4/5 would be a spurious difference signal.
  - Note: residue positions "4/5" are as stated in the deposition title; the numbering scheme (mature vs precursor numbering) for these two positions was **not independently re-derived** this session (§7).

## 3. Structure — PDB 5BV7

- **Entry:** PDB 5BV7, version 2.2; DOI 10.2210/pdb5BV7/pdb. Title: "Crystal structure of human LCAT (L4F, N5D) in complex with Fab of an agonistic antibody". **[VERIFIED]**
- **Method / resolution:** X-ray diffraction, **2.45 Å**; space group P 21 21 21; R-free 0.241 (depositor) / 0.245 (DCC); R-work 0.189/0.195; molecular replacement from experimental model PDB 4XWG. Deposited 2015-06-04; released 2015-12-16. Deposition authors: Piper, Romanow, Thibault, Walker. **[VERIFIED]** (RCSB structure/experiment pages, retrieved 2026-11-19; matches frozen task files' claims of X-ray 5BV7 reference.)
- **Chains present in the asymmetric unit (wwPFB validation report, mol → chain → length):** A=422, L=214, H=233, B=213, C=238, D=7 residues. **[VERIFIED]** (wwPDB full validation report PDF, retrieved 2026-11-19.) The entry therefore contains **two antigen copies and/or two Fab copies** (chains A and L ≈ LCAT-length ~416–422; chains H/B and C/D pairings plausible; chain D=7 residues is a short modeled fragment). The exact identity/assignment of *all* chains (which heavy pairs with which light, which LCAT copy) was **not independently re-derived** (§7).
- **Dataset chain assignment (heavy C / light B / antigen A):** all three identifiers exist in 5BV7, and their lengths are consistent with the proposed roles (C=238 ≈ Fab heavy VH-CH1; B=213 ≈ Fab light VL-CL; A=422 ≈ LCAT). **[INTERNALLY-CONSISTENT]** — see §4 for verification status of the *mapping itself*.
- **IMGT numbering in the released dataset entry:** declared in the frozen task spec and benchmark reference; **[UNVERIFIED]** this session — requires the released `datasets.zip` (see §4/§7).
- **Conformational note relevant to context:** the literature describes 5BV7 LCAT as the "open" lid-loop conformation (lid ≈ residues 225–248) versus the "closed" 5TXF, and cautions that the open lid in 5BV7 may be influenced by crystal contacts (adjacent crystal mate's C-terminal residues reaching into the active site), though Fab-bound LCAT was more stable in subsequent MD. **[VERIFIED as published discussion]** (Manthei et al. discussion as surfaced via JLR rHDL-modeling article, retrieved 2026-11-19.) Any downstream epitope/structure interpretation should treat the lid region conformation as crystal-conditioned.

## 4. Dataset-to-PDB Chain/Residue Mapping Verification

- **Claim:** benchmark entry `5bv7` in the authors' AbFlow RAbD test manifest (`datasets/RAbD/test.json` inside `datasets.zip`, HuggingFace `wenda8759/AbFlow`) assigns heavy **C**, light **B**, antigen **A**, with IMGT numbering. **[INTERNALLY-CONSISTENT]** — stated identically in both frozen files (task spec line 11–12 and benchmark reference line 9, which also cites the HF dataset URL).
- **What was verified this session:** PDB 5BV7 exists and chains A/B/C all exist with lengths compatible with antigen-A / light-B / heavy-C roles (§3). The AbFlow arXiv manuscript (2602.07084) exists and is an antibody full-atom design paper involving CDR-H3. The HuggingFace dataset repository `wenda8759/AbFlow` is cited by the frozen benchmark file.
- **What was NOT verified:** the actual bytes of `datasets/RAbD/test.json` were **not downloaded/inspected** in this phase; the chain assignment and IMGT numbering therefore rest on the frozen files' declaration plus consistency with the PDB entry, not on direct dataset inspection.
- **Mask provenance:** the exact frozen mask comes from the **evaluator-supplied masked input delivered in a later phase**. **Actual masked-input bytes have NOT been seen in this phase.** The CDR-H3 region definition recorded here is the **IMGT CDR-H3 definition, as declared in the task spec** ("declared CDR boundaries", IMGT numbering in the released entry). No mask residue list is asserted here, and none should be invented downstream before the masked input is received and hashed.
- **Rule for the next phase:** before generation, verify the masked input's chain IDs and numbering against this mapping (5BV7 native PDB identifiers C/B/A) and record the comparison; "prepared chain identifiers are not necessarily native PDB identifiers" (frozen task spec, line 16).

## 5. Reference Exposure and Training-Overlap Statement

- The reference structure (PDB 5BV7, released **2015-12-16**) and the dataset manifest were public well before this benchmark. **[VERIFIED release date]** **This task is therefore NOT inherently blind.**
- Models trained on SAbDab/RAbD-style corpora may have seen the native 5BV7 CDR-H3 sequence and structure during training. High recovery metrics could reflect memorization/copying of the public reference rather than design capability.
- **Rules carried from the frozen files:** (a) "Freeze generated sequences and rankings before evaluating native recovery. **A copied reference is not a new design.**" (b) Record reference/template exposure and possible training overlap with every result; copied native outputs do not demonstrate design (benchmark acceptance boundary, Input isolation row).
- Consequence for reporting: any 5BV7 candidate scores must be reported with an explicit reference-exposure caveat and cannot be presented as evidence of blind generalization.

## 6. Benchmark-Reference Provenance (AbFlow Aggregates)

- **Source:** AbFlow, KDD 2026; manuscript v2, September 2026; arXiv 2602.07084v2 (arXiv existence confirmed this session: "AbFlow: End-to-end Paratope-Centric Antibody Design by Interaction-Enhanced Flow Matching", Wang et al. 2026); DOI 10.1145/3770854.3780296; dataset at HF `wenda8759/AbFlow` `datasets.zip` (60-entry RAbD test manifest including 5BV7). **[VERIFIED: arXiv entry exists and topic matches; VERIFIED: PDB/dataset context above; INTERNALLY-CONSISTENT: the aggregate numbers themselves are transcribed from the frozen benchmark reference and were not recomputed]**
- **Table 1 (mean ± SD over 60 RAbD test cases), direction:**

  | Metric | Value | Direction |
  |---|---:|---|
  | AAR | 0.4234 ± 0.1334 | higher |
  | TM-score | 0.9736 ± 0.0090 | higher |
  | lDDT | 0.8522 ± 0.0216 | higher |
  | CAAR | 0.2824 ± 0.2037 | higher |
  | RMSD | 8.25 ± 4.55 Å | lower |
  | DockQ | 0.423 ± 0.161 | higher |

- **Table 2 (separate multi-CDR and full-atom evaluations):** multi-CDR RMSD H1/H2/H3 = 0.63/0.55/1.83 Å; L1/L2/L3 = 0.64/0.25/0.65 Å; full-atom RMSD 1.102 Å; full-atom TM/lDDT/DockQ = 0.9707/0.8151/0.431.
- **Mandatory cautions (all stated in the frozen benchmark file; carried unchanged):**
  1. These are **aggregate** values, not published 5BV7 candidate scores. One case cannot establish the paper's mean or SD; conversely a single-case result says nothing about the aggregate.
  2. **Table 1 and Table 2 RMSDs must not be merged** — they come from different evaluation scopes (8.25 Å Table-1 RMSD is not the H3 1.83 Å Table-2 multi-CDR value, and neither is the 1.102 Å full-atom value).
  3. The paper's **RMSD definition differs between Section 5.2 and Appendix C** (atom selection/alignment); this must be resolved before claiming exact reproduction of any RMSD number.
  4. **lDDT** (agreement to a reference structure) is distinct from **pLDDT** (model-predicted confidence); never substitute one for the other.
  5. Published method results are not necessarily best on every metric across all comparators.
  6. Direct arXiv v2 table transcriptions were not re-fetched byte-for-byte this session (§7); numbers above are the frozen benchmark file's transcription, internally consistent with the task spec.

## 7. Evidence Gaps (not independently verified this session)

1. **UniProt direct entry fetch** for P04180 (web_extract unavailable; identity P04180 cross-confirmed only via Protein Atlas/GeneCards renderings of UniProt text). Needed: direct UniProt API/page retrieval.
2. **Exact deposited residue ranges/numbering** for chains A/B/C in 5BV7 (e.g., author vs IMGT vs mature-LCAT numbering, and the numbering context of the L4F/N5D positions). Needed: download of the 5BV7 mmCIF/PDB format file and numbering reconciliation.
3. **Complete chain map of the asymmetric unit** (which chains form each Fab; second LCAT copy L; fragment D=7 residues; biological assembly composition). Needed: mmCIF entity/polymer inspection (validation report gives lengths only).
4. **`datasets/RAbD/test.json` contents** — the actual `5bv7` record fields (chain IDs, IMGT numbering, any CDR annotations). Needed: download of `datasets.zip` from HuggingFace `wenda8759/AbFlow` and inspection of the `5bv7` entry.
5. **Masked-input bytes** (exact CDR-H3 mask, masked coordinates format) — deliberately absent this phase; arrives from the evaluator in a later phase. No mask list asserted here.
6. **Epitope residue list / Fab–LCAT interface residues** — not retrieved; would require mmCIF contact analysis or the Gunawardane 2016 paper's interface description. Not fabricated here.
7. **Native CDR-H3 sequence/length of 5BV7 Fab** — intentionally withheld knowledge for scoring; not searched and not recorded, by design.
8. **Byte-level verification of AbFlow Tables 1–2 values** against the arXiv v2 HTML and of the RMSD-definition discrepancy (Section 5.2 vs Appendix C) — requires full retrieval of the arXiv v2 text.

## 8. Workflow Implications (for downstream phases)

- **Input verification gate:** before any generation, hash the evaluator-supplied masked input; reconcile its chain IDs/numbering with PDB 5BV7 native identifiers (C/B/A per frozen mapping) and record the comparison artifact.
- **Antigen identity gate:** preserve L4F/N5D; label the construct as "5BV7 LCAT (L4F/N5D)", distinct from WT P04180, in all comparisons.
- **Context:** full Fab–LCAT complex context matters (DockQ requires the held-out complex with explicit chain mapping and metric version); 5BV7's lid-loop conformation is crystal-conditioned — treat antigen-side interpretation near the lid with caution.
- **Reporting discipline:** keep per-candidate 5BV7 results separate from AbFlow aggregates; never merge Table 1/Table 2 RMSDs; resolve the RMSD atom-selection/alignment definition before any "reproduction" claim; attach the reference-exposure caveat to all recovery metrics; freeze designs before native-recovery evaluation.
- **Metric scope declarations:** each reported AAR/CAAR/RMSD/TM/lDDT/DockQ must state atoms, correspondence, alignment, evaluated region, contact definition (for CAAR) and metric version.

---

## Source List

1. Frozen task spec: `/home/boltzmann10/new_agent_scienece_env/science-environments/environments/antibody_design/tasks/monoclonal_antibody_design/task_004_lcat_reference_fab_cdrh3_reconstruction.md` (sha256 bc41fada…800b).
2. Frozen benchmark reference: `/home/boltzmann10/new_agent_scienece_env/science-environments/environments/antibody_design/benchmark/monoclonal_antibody_design/task_004_lcat_reference_fab_cdrh3_reconstruction/reference.md` (sha256 7c8fc8f4…d403).
3. RCSB PDB 5BV7 structure summary + experiment pages (rcsb.org/structure/5BV7, rcsb.org/experimental/5BV7), retrieved 2026-11-19 — title, L4F/N5D, X-ray 2.45 Å, R-values, space group, dates, chains, mutation flag, OPM membrane flag, 4XWG starting model.
4. wwPDB Full X-ray Validation Report for 5BV7 (files.rcsb.org/validation/view/5bv7_full_validation.pdf, dated 2026-04-25 in the retrieved rendering), retrieved 2026-11-19 — chain lengths A/L/H/B/C/D = 422/214/233/213/238/7.
5. Gunawardane R.N. et al. (2016) *J Biol Chem* 291:2799–2811, PubMed 26644477, DOI 10.1074/jbc.M115.672790 — agonistic anti-LCAT human antibodies (primary citation of 5BV7; title/abstract metadata retrieved via RCSB).
6. UniProtKB P04180 function/disease annotation as rendered by Human Protein Atlas (v23, ENSG00000213398) and GeneCards, retrieved 2026-11-19.
7. Manthei et al. discussion of 5BV7 "open" vs 5TXF "closed" LCAT lid (residues 225–248) and crystal-contact caveat, as surfaced in *J Lipid Res* rHDL-modeling article (jlr.org), retrieved 2026-11-19.
8. AbFlow arXiv 2602.07084 (Wang et al., 2026) — title/existence confirmed via arXiv/ADS search, retrieved 2026-11-19; Table values transcribed from frozen benchmark file (source 2), not recomputed.

*Retrieval limitations this session: `web_extract` URL-content extraction unavailable (backend error); verification relied on web-search result renderings of the primary pages. Items depending on full-text or dataset inspection are listed in §7.*
