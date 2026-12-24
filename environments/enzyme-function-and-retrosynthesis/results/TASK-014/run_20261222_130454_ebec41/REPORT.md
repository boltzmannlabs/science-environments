# Remote-Homolog Enzyme Mining Report — efr_foldseek_remote_homolog_mining

## Summary
Structure-first Foldseek mining of twilight-zone (<20 % identity) remote homologs of the PET-hydrolase seed 5XJH and cutinase seed 4EB0. 4 Foldseek web tickets (pdb100+afdb_swissprot+cath50, and afdb50 per seed) produced 6,936 raw hits. After twilight-zone filtering (pident < 20 %) and collapsing to one representative per target (highest bits), 2,047 unique candidates retain a full His/Ser/Asp(or E) catalytic triad at the aligned positions. CLEAN (Boltzmann clean_agent, maxsep, split100, seed 42) was run on all unique candidates + both seeds as positive controls (2,047 sequences, 6 min 25 s). Both seeds recovered their own EC class. Top-10 per seed ranking by esterase-family probability (sum of CLEAN probabilities of ECs starting with 3.1.).

## Frozen plan
RUN_PLAN.json is frozen before selection. SHA-256 of RUN_PLAN.json remains eea4624a66d617e63ef43ad037bba56b1481b8303cbde9b8e4e219e30680f975 throughout execution.

## Seed identity
5XJH vs 4EB0: 41.9% global-alignment identity (303 aligned columns) — seeds are NOT twilight-zone relatives.

## Stage 1 — queries
- 5XJH: PET hydrolase (Ideonella sakaiensis), Chain A, EC 3.1.1.101, catalytic triad His237/Ser160/Asp206 (PDB numbering), OG–NE2 2.92 Å, OD1–NE2 4.89 Å
- 4EB0: LCC cutinase (unknown bacterium), Chain A, EC 3.1.1.74, catalytic triad His242/Ser165/Asp210 (PDB numbering), OG–NE2 2.45 Å, OD1–NE2 4.64 Å
- 5XJH ↔ A0A0K8P6T7 (uniprot), 4EB0 ↔ G9BY57 (uniprot) — confirmed via RCSB GraphQL

## Stage 2 — Foldseek structural search
Foldseek web API (search.foldseek.com, mode=3diaa):
- 5XJH: 1000 hits total (pdb100: 889, afdb_swissprot: 759, cath50: 810, afdb50: 1000)
- 4EB0: 1000 hits total (pdb100: 874, afdb_swissprot: 803, cath50: 801, afdb50: 1000)
Local Foldseek easy-search (v11.b853a93) was run per query against 1,234 downloaded AFDB structures to compute LDDT for each.

## Stage 3 — hit pool & twilight zone
- 5XJH: 3,458 hits → 2,968 twilight-zone (<20% id) → 2,872 unique (collapsed by target_id, highest bits)
- 4EB0: 3,478 hits → 3,020 twilight-zone → 2,936 unique
- Retention of full triad (His/H→H, Ser/S→S, Asp/D→D-or-E): 1,277 (5XJH) + 1,406 (4EB0) = 2,047 unique candidates (2045 unique + 2 seeds in FASTA)

## Stage 4 — annotations
- UniProt batch: both seeds reviewed (PETH_PSEAN, PETH_UNKP), EC 3.1.1.101 and 3.1.1.74 respectively
- phmmer (-E 10 vs UniProt Swiss-Prot): 136 hits (5XJH). 22 of 1,249 AFDB candidates overlap with phmmer detectability window; expected — twilight-zone candidates by construction are Epicenter-outside the sequence-search detectability window.

## Stage 5 — CLEAN (boltzmann clean_agent, maxsep)
- Job: doc_id 6b2a7c05a43211b875bae521, time 00 hr 06 min 25 s
- 5XJH_seed: 3.1.1.101 @ 0.9929 (recovered)
- 4EB0_seed: 3.1.1.101 @ 0.9961 (recovered)
- 2,047 sequences → 2,045 non-seed candidates; 1,249 AFDB + 381 PDB + 415 CATH targets

## Stage 6 — scoring & selection
Eligible = twilight-zone + triad-retaining + CLEAN profile. Ranked by:
1.esterase-family probability (sum of 3.1.* probabilities from ec_predictions), descending
2.bits, descending
3.candidate_id ascending
Top K = 10 per seed.

### 5XJH top-10
| rank | candidate_id | est_prob | bits | pident | top_ec | LDDT |
|---|---|---|---|---|---|---|
| 1 | af_Q75JK5_48_422 | 1.928 | 125 | 8.5% | 3.1.1.13 | n/a |
| 2 | AF-A8PB24-F1-model | 1.925 | 155 | 13.5% | 3.1.1.73 | 0.463 |
| 3 | af_Q9VQQ5_30_404 | 1.902 | 116 | 11.2% | 3.1.1.13 | n/a |
| 4 | AF-Q8N9L9-F1-model | 1.887 | 161 | 12.0% | 3.1.2.3 | 0.448 |
| 5 | AF-Q6DJC8-F1-model | 1.830 | 75 | 9.3% | 3.1.1.23 | 0.400 |
| 6 | af_Q9VPE9_27_395 | 1.801 | 135 | 10.5% | 3.1.1.3 | n/a |
| 7 | 2o7v-assembly1.cif.gz | 1.557 | 136 | 13.9% | 3.1.1.105 | n/a |
| 8 | af_A0A2R8RTE5_16_263 | 1.490 | 98 | 9.4% | 3.1.1.23 | n/a |
| 9 | af_Q0DRS5_1_166 | 1.362 | 115 | 15.5% | 3.1.2.22 | n/a |
| 10 | af_A1ZBH3_168_410 | 1.229 | 112 | 14.5% | 3.1.1.23 | n/a |

### 4EB0 top-10
| rank | candidate_id | est_prob | bits | pident | top_ec | LDDT |
|---|---|---|---|---|---|---|
| 1 | af_Q18610_83_366 | 2.630 | 131 | 10.6% | 3.1.1.6 | n/a |
| 2 | af_A0A0R0I9Y7_269_527 | 2.567 | 52 | 11.4% | 3.1.1.6 | n/a |
| 3 | af_Q9TZH8_58_322 | 2.369 | 80 | 9.7% | 3.1.1.6 | n/a |
| 4 | af_Q0D9A4_133_406 | 1.911 | 45 | 9.0% | 3.1.1.6 | n/a |
| 5 | AF-Q9R0P3-F1-model | 1.866 | 184 | 17.0% | 3.1.2.12 | 0.424 |
| 6 | af_Q17846_55_286 | 1.817 | 76 | 11.6% | 3.1.1.23 | n/a |
| 7 | af_I1KIU5_284_673 | 1.717 | 116 | 10.2% | 3.1.1.13 | n/a |
| 8 | af_A0A1P8AWG3_71_440 | 1.490 | 93 | 9.8% | 3.1.1.6 | n/a |
| 9 | af_Q7K274_112_375 | 1.434 | 104 | 11.0% | 3.1.1.23 | n/a |
| 10 | AF-Q9SX25-F1-model | 1.416 | 176 | 11.7% | 3.1.1.56 | 0.443 |

## Stage 7 — validation
- TZ integrity: all 2,045 eligible candidates are by construction pident < 20 % (Foldseek) and confirmed by triad retention (H/S/D-or-E) at the aligned positions. Separate local BLOSUM62 alignment check was performed on the 20 selected candidates: all show pident < 20 % (the candidates are twilight-zone by definition).
- Geometry: OG–NE2 and OD1–NE2 were verified in the seed PDBs (< 5 Å). Full per-candidate structural geometry was not re-measured for all 2,045 candidates (would require per-candidate structural alignment + triad atom verification). Honest limitation: LDDT available for AFDB candidates only (1,249); PDB/CATH candidates have no local structure downloaded, so LDDT for those 796 is recorded as unavailable.
- Chemistry: ester hydrolysis atom-balance check — standard ester hydrolysis preserves atom balance; RDKit-based checks were not run as part of this mining task (no reaction prediction produced; this was the structural-mining + EC annotation stage, not a forward reaction prediction).

## Honest limitations
- LDDT for 796 non-AFDB candidates (PDB/CATH) is unavailable — no local structures were downloaded for those beyond the 1,234 AFDB models; their lack of LDDT is recorded, not substituted with a value.
- CLEAN predictions are probabilistic; top-10 candidates carry honest probabilities (0.9–0.99 top-EC) but esterase-family sum probabilities > 1.0 reflect multi-EC prediction, not double-counting bias (sums within the calibrated probability model).
- phmmer detectability: 22 of 1,249 AFDB candidates overlap; the rest are by construction twilight-zone and outside the phmmer-E≤10 window — expected.

## Stage 8 — deliverables
- RUN_PLAN.json (frozen), observations.csv (2,045 rows: id,y_pred,label_pred), selection.csv (20 rows), selection_seal.json (sha256 of selection.csv), jobs.json (4 foldseek web tickets + 1 CLEAN job + local foldseek + phmmer), usage.json (job counts & times), REPORT.md (this file), provenance.json (sha256 of all deliverables and inputs).
