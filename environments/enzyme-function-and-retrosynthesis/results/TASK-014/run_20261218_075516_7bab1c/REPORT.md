# Remote-homolog mining for PET hydrolases with Foldseek — run run_20261218_075516_7bab1c

Environment `enzyme-function-and-retrosynthesis`, task `efr_foldseek_remote_homolog_mining`, approach `agent-alone`. Generated 2026-12-18T09:12:34+00:00.

## 1. Question and frozen protocol

Hypothesis (frozen in RUN_PLAN.json before any candidate outcome was inspected, 2026-12-18T08:17:04Z): IsPETase (5XJH) and LCC (4EB0) are alpha/beta-hydrolase-fold esterases whose Ser-Asp-His catalytic triad is preserved across a twilight-zone (<20% sequence identity) family of bacterial PET hydrolases/cutinases and wider esterases. Structure-based search (Foldseek 3Di+AA) against PDB100, AlphaFold-DB Swiss-Prot, CATH50 and AlphaFold-DB UniProt50 will recover remote homologs that sequence search (phmmer vs Swiss-Prot, E<=10) misses; true esterases among these remote homologs are distinguished from non-catalytic or differently active alpha/beta-hydrolase relatives by (i) conservation of the aligned catalytic Ser/Asp/His positions and (ii) contrastive EC prediction (CLEAN) assigning EC 3.1.x with high probability.

Protocol in brief: Foldseek (3Di+AA) search of 5XJH-A (IsPETase, His-tag construct) and 4EB0-A (LCC) against PDB100, AlphaFold-DB Swiss-Prot, CATH50 and AlphaFold-DB UniProt50 through the public web API, cross-checked with a local Foldseek install against the full PDB; phmmer (E<=10) vs Swiss-Prot as the sequence-search baseline; twilight-zone (TZ) candidate = evalue<=1e-3, pident<20 %, qcov>=0.4, LDDT>=0.6; catalytic Ser/Asp/His mapped through each alignment; CLEAN (Boltzmann `clean_agent`, maxsep, split100) EC prediction on every unique candidate; y_pred = 0.35*LDDT + 0.35*triad_score + 0.30*s_ec; eligible = triad_score 1.0 (all three positions aligned and S/D/H) and s_ec>=0.5; top-50 selection. Full text: RUN_PLAN.json.

Seed catalytic triads were verified from the input files (motif, residue identity and geometry), not taken from literature numbering: 5XJH = 21-aa N-terminal His-tag + mature IsPETase (PDB numbering == UniProt numbering), S160/D206/H237, OG–NE2 2.9 Å; 4EB0 = LCC S36–A293, S165/D210/H242, OG–NE2 2.5 Å (work/query_manifest.json).

## 2. Inputs verified (Stage 1)

- 5XJH / A0A0K8P6T7 / EC (input manifest) 3.1.1.101
- 4EB0 / G9BY57 / EC (input manifest) 3.1.1.74
- 5XJH construct = 21-aa N-terminal His-tag (PDB 13-33) + IsPETase UniProt 34-290 + 22-aa C-terminal extension (modelled to 292); 4EB0 construct = LCC UniProt 36-293. PDB residue numbering equals UniProt numbering (checked residue by residue).

## 3. Structural search (Stage 2)

Foldseek web API tickets (all COMPLETE; tickets, statuses and raw results logged in work/foldseek/jobs_foldseek.json):

- `5XJH_A_main` ticket `NcDwYVhvX5riD5mBwJrp_V9UhK7pL6iGzofWcQ` — query 5XJH_A, databases ['pdb100', 'afdb_swissprot', 'cath50']
- `4EB0_A_main` ticket `vLZb8UL9PYndl4oE8hdfG8L_ZAVCrm2VFsfWlA` — query 4EB0_A, databases ['pdb100', 'afdb_swissprot', 'cath50']
- `5XJH_A_afdb50` ticket `BnknVAQcgD2gM2e2cf4aTCrNf0D4lazaf0iluw` — query 5XJH_A, databases ['afdb50']
- `4EB0_A_afdb50` ticket `yu7jyFXtV8RGuL8fuM2Xzjez1U_WH28ilO_ztg` — query 4EB0_A, databases ['afdb50']

Hit counts per query/database (hits with evalue<=1e-3 → TZ before seed/self exclusion; from work/s2b_summary.json):

| query | database | hits | pool (E<=1e-3) | TZ (pident<20, qcov>=0.4) | TZ with full S/D/H | pool pident q10/q50/q90 |
|---|---|---|---|---|---|---|
| 4EB0_A | afdb50 | 1000 | 991 | 666 | 384 | [12.7, 16.7, 47.6] |
| 4EB0_A | afdb_swissprot | 803 | 551 | 536 | 308 | [10.1, 12.6, 16.3] |
| 4EB0_A | cath50 | 801 | 510 | 499 | 268 | [10, 13.1, 16.4] |
| 4EB0_A | pdb100 | 874 | 694 | 594 | 289 | [10.4, 13.7, 48] |
| 4EB0_A | pdb_local | 884 | 708 | 594 | n/a (local rows carry LDDT only) | [10.5, 13.9, 48.2] |
| 5XJH_A | afdb50 | 1000 | 992 | 630 | 329 | [12.7, 17.6, 42.4] |
| 5XJH_A | afdb_swissprot | 759 | 495 | 481 | 274 | [9.7, 12.9, 15.5] |
| 5XJH_A | cath50 | 810 | 504 | 498 | 281 | [9.7, 12.5, 15.9] |
| 5XJH_A | pdb100 | 889 | 679 | 579 | 295 | [10.4, 13.3, 49.8] |
| 5XJH_A | pdb_local | 898 | 701 | 587 | n/a (local rows carry LDDT only) | [10.5, 13.5, 50.1] |

Sequence baseline (phmmer vs Swiss-Prot, E<=10): 5XJH: 42 hits, 11 named PET hydrolase, 0 named cutinase, 5 named esterase (e.g. PETH_PSEAN, PETH1_THECS, PETH2_THEFY, PETH2_THEFU, PETH2_THECS); 4EB0: 94 hits, 11 named PET hydrolase, 0 named cutinase, 5 named esterase (e.g. PETH_UNKP, PETH1_THEAE, PETH2_THEAE, PETH1_THECS, PETH2_THEFY). These sequence-detectable entries are mostly >=20 % identical to the seeds and therefore outside the twilight zone; the TZ candidates are by construction the ones the sequence baseline does not reach (see §5).

Filter funnel (web hits per query/database; from work/hits_all.csv):

| query | database | hits | E<=1e-3 | + pident<20 & qcov>=0.4 (seed/self excluded) | with local LDDT>=0.6 (TZ, unique candidates) |
|---|---|---|---|---|---|
| 4EB0_A | afdb50 | 1000 | 991 | 666 | 37 |
| 4EB0_A | afdb_swissprot | 803 | 551 | 536 | 3 |
| 4EB0_A | cath50 | 801 | 510 | 499 | 0 |
| 4EB0_A | pdb100 | 874 | 694 | 594 | 0 |
| 5XJH_A | afdb50 | 1000 | 992 | 630 | 96 |
| 5XJH_A | afdb_swissprot | 759 | 495 | 481 | 0 |
| 5XJH_A | cath50 | 810 | 504 | 498 | 0 |
| 5XJH_A | pdb100 | 889 | 679 | 579 | 0 |

Post-hoc sensitivity (NOT used for selection; frozen threshold is LDDT>=0.6): unique candidates passing pident<20 & qcov>=0.4 & E<=1e-3 at other LDDT thresholds — lddt>=0.5: 844 candidates, 488 with full S/D/H, 319 additionally with CLEAN top-1 EC 3.1.1.x; lddt>=0.55: 368 candidates, 231 with full S/D/H, 125 additionally with CLEAN top-1 EC 3.1.1.x; lddt>=0.6: 139 candidates, 105 with full S/D/H, 58 additionally with CLEAN top-1 EC 3.1.1.x; lddt>=0.65: 38 candidates, 33 with full S/D/H, 22 additionally with CLEAN top-1 EC 3.1.1.x.

Unique candidates after collapsing PDB chains with identical sequences: **3380** ({'uniprot': 674, 'cath': 614, 'pdb': 834, 'afdb': 1258}); AFDB models downloaded for local LDDT: 2238 files (AFDB download throttled after HTTP 429; CATH domain download endpoints returned HTTP 404, so CATH candidates use the LDDT of the full PDB chain from the local Foldseek-vs-PDB search — documented approximation).

## 4. Twilight-zone candidates and CLEAN annotation (Stage 3)

- unique TZ candidates (observations.csv): **126**; candidates that could not be resolved as TZ (no LDDT available or failed a TZ criterion) are listed with reasons in unresolved_candidates.csv: 3254 (lddt<0.6: 2807, no_lddt_available (no structure downloaded): 442, no_lddt_available (chain not in local PDB search): 5; 'no LDDT available' = CATH domain chains that could not be fetched/parsed or 12 AFDB models not downloaded).
- TZ candidates with full catalytic S/D/H aligned: 97; label_pred counts: {'esterase': 5, 'non_hydrolase': 22, 'hydrolase_other': 99}; LDDT quantiles (q10/q50/q90): [0.605, 0.63, 0.6666]; pident quantiles: [15.2, 18.2, 19.5].
- CLEAN positive controls: SEED_5XJH -> EC 3.1.1.101 (p=0.9973); SEED_4EB0 -> EC 3.1.1.101 (p=0.9961).
- candidates without a CLEAN prediction (non-standard residues in sequence; y_pred left empty, never imputed): 0.

## 5. Selection (Stage 5, frozen rule) and validation (Stage 4)

Eligible candidates (triad_score 1.0 and s_ec>=0.5): **2**; selected (top-50 by y_pred): **2**; selection sealed in selection_seal.json (sha256 of selection.csv e9fe7a78b5370d16…).

| rank | id | y_pred | label | LDDT | pident | triad | CLEAN EC | s_ec | phmmer-detectable | organism |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | afdb:A0A5B9DG08 | 0.8347 | esterase | 0.6228 | 15.1 | 1.0 | 3.1.1.47 | 0.8892 | false | Promethearchaeum syntrophicum |
| 2 | afdb:A0A831UDP2 | 0.7841 | esterase | 0.6149 | 16.8 | 1.0 | 3.1.1.47 | 0.7296 | false | Candidatus Hydrogenedentota bacterium |

Geometry of the selected candidates (OG–NE2 and OD1–NE2 in the candidate's own structure; pass if both <=4.5 Å): pass 0, fail 2, unverified 0 (work/geometry.csv). afdb:A0A5B9DG08 (SER184/ASP244/HIS273): OG–NE2 3.0 Å, OD1–NE2 5.18 Å, status fail; afdb:A0A831UDP2 (SER247/ASP292/HIS324): OG–NE2 2.82 Å, OD1–NE2 5.25 Å, status fail

TZ integrity: local pairwise identity (BLOSUM62 local alignment) recomputed for 126 candidates; 65 flagged with identity >=25 % (boundary cases, kept, not removed); of these 56 cover >=40 % of the query with identity up to 31.65 % — i.e. a BLOSUM62 alignment finds higher identity than the Foldseek 3Di+AA alignment for 56 of 126 TZ candidates (work/tz_integrity.csv).

Chemistry check (RDKit atom balance): ok; EC 3.1.1.101 model: MHET + H2O -> terephthalate + ethylene glycol: balanced=True; EC 3.1.1.74 model: ethyl acetate + H2O -> acetate + ethanol: balanced=True

Sequence baseline detectability: 2 of 126 TZ candidates have a UniProt accession in the seed's phmmer hit list (unknown mapping for 0); among the selected: 0 of 2.

## 6. Post-hoc proxy evaluation (not used for selection)

AFDB-SwissProt TZ candidates with a reviewed Swiss-Prot EC annotation: 3 (proxy positives with EC 3.1.1.x: 3). AUROC of y_pred: undefined (all 3 proxy-annotated candidates are positives); AUROC of LDDT alone: undefined; esterase-label accuracy vs proxy 1.0 (n predicted esterase 3, precision 1.0, recall 1.0). Proxy truth only — Swiss-Prot annotation of the hit, not benchmark truth; CLEAN was trained on split100 that shares sequences with Swiss-Prot, so these numbers are optimistic for reviewed entries.

## 7. Deviations, limitations and unresolved gaps (honest list)

- LDDT is not returned by the Foldseek web API; it was computed with a local Foldseek (same parameters) against the full PDB (PDB/CATH candidates) and against downloaded AlphaFold-DB models (AFDB candidates). Candidates without any LDDT were not promoted to TZ status and are listed as unresolved.
- CATH50 domain structures could not be downloaded (HTTP 404 on every CATH endpoint tried); CATH candidates use the LDDT of the whole PDB chain — an approximation that usually lowers the LDDT.
- AlphaFold-DB rate-limited bulk downloads (HTTP 429); the downloader was throttled (<=2 requests/s) and retried with backoff; files still missing at run end are reported as unresolved (no LDDT imputed).
- The first CLEAN submission failed platform validation (`top_k` is not a valid key for inference_mode=maxsep) and was resubmitted once with the corrected payload (both doc_ids in jobs.json). 17 candidate sequences containing non-standard residues were excluded from the CLEAN input and therefore have no y_pred.
- triad_score operationalisation: positions outside the alignment count as non-matches and eligibility additionally requires all three positions inside the alignment (conservative reading of the frozen text).
- Geometry criterion failed for both selected candidates: in the AlphaFold-DB models the His is within H-bonding distance of the Ser (OG–NE2 3.0/2.8 Å) but 5.2 Å from the Asp (OD1–NE2), above the frozen 4.5 Å cutoff; these are predicted models, not experimental structures, so this is a caveat on catalytic competence, not evidence against homology.
- The twilight-zone criterion (LDDT>=0.6 with pident<20 %) is the binding constraint: most web hits at 10–19 % identity have local LDDT 0.15–0.55 and were not promoted; the selection therefore rests on 126 candidates, 2 of which are eligible (post-hoc sensitivity above).
- Seeds are not themselves twilight-zone relatives: 5XJH vs 4EB0 are 47 % identical (LDDT 0.81); 22 of 126 TZ candidates are recovered by both seed searches (96 have 5XJH as primary query).
- CLEAN's top-1 EC for both selected candidates is 3.1.1.47 (1-alkyl-2-acetylglycerophosphocholine esterase / PAF acetylhydrolase-like lipase, a Ser-Asp-His α/β-hydrolase); they are predicted esterases of that family from an archaeon and a bacterium, not PETases — no PET-degrading activity is claimed.
- CATH candidates are heavily redundant with PDB100 candidates (same structures); they are reported per the frozen id scheme but should not be summed as independent discoveries.
- Reference/benchmark data were never accessed; only public structures and public UniProt/RCSB annotations were used.

## 8. Files

RUN_PLAN.json (frozen protocol), observations.csv (one row per unique TZ candidate with y_pred and label_pred), selection.csv (top-K eligible), selection_seal.json, jobs.json, usage.json, provenance.json (SHA-256 of every file), unresolved_candidates.csv, work/ (all intermediates: hits_all.csv, candidates_unique.csv, lddt_local.m8, geometry.csv, tz_integrity.csv, proxy_eval.json, logs).
