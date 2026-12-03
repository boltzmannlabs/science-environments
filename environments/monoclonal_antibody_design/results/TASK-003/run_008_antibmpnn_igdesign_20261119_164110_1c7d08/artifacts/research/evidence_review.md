# Evidence review — task_003_pd1_framework_guided_cdr_design

**Reviewer:** antibody-evidence-reviewer (leaf, coordinator monoclonal-antibody-design, run sa-0-e3e917db) · **Date:** 2026-11-19 UTC
**Method:** direct inspection of raw source files on disk — dossier/tool-evidence restatements were not trusted; every consequential claim was re-derived (string counts on the paper XML, whitespace-joined supplement blocks, SEQRES prefix checks, germline reconstruction arithmetic with a standard codon table, gemmi CA<10 Å recomputation on 4ZQK.cif, RCSB JSON annotation greps, env/weight existence + sha256 probes).
**Machine-readable copy:** `research/evidence_review.json`. Nothing was edited — corrections are reported for the coordinator to decide.

## Verdict summary

- **10 findings: 8 confirmed, 2 corrected, 0 unverifiable. No blockers, no majors.** (4 of the confirmed items carry minor caveats.)
- **The dossier is fit to drive workflow composition.** All consequential claims hold against the raw sources; the two corrections are cosmetic length labels, not sequence or evidence defects.

## Findings

| ID | Claim | Verdict | Evidence locator | Severity | Stage |
|---|---|---|---|---|---|
| F1 | (a) Table 1 FR segments match paper XML verbatim, all 8, character-exact | **confirmed** | `sources/pmc12815924_fulltext.xml` Table 1 region (~offset 22561): each of the 8 segments found exactly once, byte-identical; lengths match (25/19/41/11/23/15/32/10); segments also occur 40× in MOESM1 sequence blocks | minor | Framework freeze |
| F2 | (b) H965 VH/VL match Supp. Table 6 (MOESM1) | **corrected** | `sources/41467_2025_67361_MOESM1_ESM.txt` p.7 block Anti-PD1-H965→Anti-PD1-H303: whitespace-stripped join == `Anti-PD1-H965`+VH+VL+`81.6` **exactly**; KD 81.6 nM verbatim in XML main text. **Correction:** dossier labels VH "(120 aa)"; actual length is **117 aa** (25+7+19+6+41+8+11). VL 108 aa correct. Sequence bytes exact. | minor | Comparator definition |
| F3 | (c) D12 VH/VL match 8AS0 SEQRES | **corrected** | `sources/8AS0_seqres.json`: entity 2 startswith VH claim (True; positions 121+ = CH1); entity 1 startswith VL claim (True; positions 109+ = CK). **Correction:** dossier says "residues 1–120 of VH"; VH portion is actually **1–118** (98 V + 9 CDR-H3 + 11 FR-H4). Sequence bytes exact. | minor | Comparator definition |
| F4 | (d) Germline reconstruction (FR + germline CDRs = full V gene) | **confirmed** | Recomputed from `sources/germline_references.fasta`: FR-H1+`GFTFSSY`+FR-H2+`SGSGGS`+FR-H3 = 25+7+19+6+41 = **98 aa == IGHV3-23\*01 exactly**; FR-L1+`RASQSISSWLA`+FR-L2+`DASSLES`+FR-L3 = 23+11+15+7+32 = **88 aa == IGKV1-5\*01[0:88]** (tail = `QQYNSYSP`, replaced per design). All 6 FR segments are verbatim germline substrings. IGHJ4\*02 frame+2 = `YFDYWGQGTLVTVSS` (ends in FR-H4); IGKJ1\*01 frame+1 = `WTFGQGTKVEIK` (ends in FR-L4). Claim holds. | minor | Framework freeze |
| F5 | (e) 26-residue 4ZQK interface set internally consistent | **confirmed** | Independent gemmi recomputation on `sources/4ZQK.cif` (CA atoms, chain B vs other chains, dist<10 Å): **26/26 exact match** to `pd1_interface_residues.json` (F63…E84, G124…I134); N74 = ASN; range 63–134 within ECD 25–170; no 5IUS-mutant identities (H64/V65/V66/H68/E70/G74/T78). Note: the AU has chains A,B only — the dossier's "chains A/C" describes the 2:2 biological assembly; result identical either way. | minor | Epitope mask |
| F6 | (f) 5IUS = PD-1 mutant, excluded from design antigen use | **confirmed** | `sources/rcsb_5IUS_entry.json` title "high affinity PD-1 mutant"; `rcsb_5IUS_entity1.json`: 25 mutation annotations incl. **V64H, N74G** verbatim + GPGS tag ×2. Dossier C4 exclusion matches the deposited record; N74G destroys the native glycosite inside the epitope. | minor | Structure selection |
| F7 | (g) Aggregate-vs-candidate benchmark separation correctly stated | **confirmed** (with caveat) | `pmc12815924_fulltext_flat.txt`: EF1% **7.41** verbatim with "two out of seven antibodies … positive samples" (matches dossier's 2/7); values 0.76×5, 0.95×4, 0.317×1, 745×2 present. **Caveat:** literal acronym "AUROC" appears 0× in the flat text (paper's own metric naming); the 0.76↔745-panel pairing was not string-verified. The separation RULE itself is correctly stated in dossier C6/§10.5 and tool_evidence §5. | minor | Benchmark comparison |
| F8 | resource_check.txt real, timestamped | **confirmed** | `research/resource_check.txt`: 2026-11-19T16:49:15Z; genuine nvidia-smi (RTX 3090, 9 MiB/24576 MiB, 0%, driver 580.159.03, CUDA 13.0) + free -h (21 Gi total / 11 Gi available) + df (379 G free). File sha256 = 32ba6bdb…f98 **matches** the hash declared in tool_evidence.json S14. | minor | Execution envelope |
| F9 | Conda envs igdesign/diffab/proteinmpnn/protenix_fresh/struct-filter exist | **confirmed** | Direct probes: all five exist under `/home/boltzmann10/anaconda3/envs/` (plus abmpnn_gpu). `pxdesign` **missing** — exactly as tool_evidence §4.1 honestly reports; no workflow depends on it (inherited CLAUDE.md context is wrong for this host). | minor | Execution readiness |
| F10 | Weight files exist at stated absolute paths | **confirmed** | AntiBMPNN 11 × `antibmpnn_000..100.pt` (~20 MB; sha256(020)=**3c1fbfae…** matches T2 claim). IgDesign `igdesign_acvr2b_holdout.ckpt` **11,506,422,598 B** exists (hash honestly deferred in T1); `igmpnn_acvr2b_holdout.ckpt` sha256=**5ead311d…** matches. DiffAb `codesign_single.pt`=**53d1c240…**, `codesign_multicdrs.pt`=**692113b6…** match; fixbb/structure_pred present. Protenix `protenix_base_default_v1.0.0.pt` (1.48 GB) + `protenix-v2.pt` (1.86 GB) exist. Boltz2 `boltz2_conf.ckpt` (2.29 GB) + `boltz2_aff.ckpt` (2.06 GB) exist. Sizes match S14 declarations. | minor | Execution readiness |

## Task-rule enforcement audit

| Rule | Status |
|---|---|
| Framework from actual Table 1, not germline names | PASS (F1 verbatim; germline only as cross-check, F4) |
| H965 comparator only, never parent/design input | PASS (role labeled in dossier §3.1, derived JSON, tool_evidence policy) |
| D12 sequence comparator only | PASS (labeled in both artifacts) |
| 5IUS never a design antigen | PASS (C4 + F6 mutant verification) |
| Aggregate scores never candidate-level | PASS (C6, §10.5, tool_evidence §5; F7) |
| Epitope overlap = competition hypothesis, not blockade | PASS (dossier §5 labels it a hypothesis; SPR/cell competition named as the only functional demonstration) |

## Unresolved (non-blocking)

1. F7 caveat: "AUROC" acronym and the 0.76↔745-panel sentence not string-located in the flat text (values present; rule correct).
2. IgDesign 11.5 GB checkpoint sha256 not recomputed (declared read-cost decision; existence + size verified here; recomputable on request).
3. H965 has no experimental structure (dossier C7) — inherent to the published record, correctly labeled predicted-only.

## Bottom line

The antigen dossier's consequential claims all survive direct raw-source re-derivation, and the tool-evidence readiness essentials (resource check, envs, weights, hashes) are all real on disk. The only defects found are two length labels (H965 VH 120→117 aa; D12 VH 1–120→1–118) — reported, not fixed. **Fit for workflow composition.**
