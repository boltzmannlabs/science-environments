# REPORT - Foldseek 3Di+AA remote-homolog mining for PET-hydrolase / esterase (EC 3.1.1.*)

Run: `run_20261222_122658_8dee55` | Task: `efr_foldseek_remote_homolog_mining` | Approach: `agent-alone` | Generated: 2026-12-22T13:48:41Z

## 1. Task and hypothesis

Two structurally validated seed enzymes - IsPETase (5XJH chain A, UniProt A0A0K8P6T7,
EC 3.1.1.101) and LCC cutinase (4EB0 chain A, UniProt G9BY57, literature EC 3.1.1.74) -
were used to mine public structure databases for remote homologs in the sequence
twilight zone (< 20% identity) that sequence-only search misses, then to select the
10 best structural candidates predicted to carry esterase/PET-hydrolase (3.1.*) activity.

Hypothesis (frozen in RUN_PLAN.json before any candidate outcome was inspected):
Foldseek 3Di+AA structural search recovers twilight-zone relatives of the Ser-His-acid
hydrolase fold that phmmer/HMM sequence search does not, and a structure-first evidence
chain (triad mapping + local LDDT + CLEAN EC prediction) identifies confident 3.1.1.*
candidates.

## 2. Seed validation (positive controls)

| Seed | Construct | Triad (PDB numbering) | UniProt | CLEAN positive control |
|---|---|---|---|---|
| 5XJH | IsPETase, chain A | Ser160 / His237 / Asp206 | A0A0K8P6T7 | 3.1.1.101 (p=0.9929) |
| 4EB0 | LCC cutinase, chain A | Ser165 / His242 / Asp210 | G9BY57 | 3.1.1.101 (p=0.9961) |

- Triad geometries verified in the seed structures (OG-NE2 and NE2-acid contacts < 3.6 A;
  scripts/verify_seeds.py). Both seeds carry complete Ser-His-acid triads.
- Seed-seed pairwise identity 49.6% (recomputed by this script) - the two seeds
  are NOT each other's twilight-zone relatives, so they form an independent two-seed panel.
- CLEAN predicts 3.1.1.101 for both seeds with p > 0.99. For 5XJH this is the exact
  literature EC. For 4EB0 the literature EC is 3.1.1.74 (cutinase); CLEAN's top-1 is
  3.1.1.101 - the family-level control (3.1.1.*) passes, the exact-EC control does not.
  This is reported honestly and motivates scoring at the 3.1.* family level (y_pred).

## 3. Methods

1. **Structural screen (Foldseek Web API)** - both seed query PDBs (protein-only, first
   chain, truncated at first TER) submitted with `mode=3diaa`, `iterativesearch=false`
   against pdb100, afdb_swissprot, cath50, afdb50 (4 tickets, all COMPLETE). Server
   defaults applied (e-value cut 10). 21-column m8 outputs parsed
   (scripts/parse_hits.py -> work/hits_all.csv, 6936 hit rows).
2. **Twilight-zone definition (frozen)** - e-value <= 1e-3, pident < 20.0, qcov >= 0.5;
   self-hits (5xjh*/4eb0* targets) and the seeds' own UniProt entries excluded.
3. **Entity collapse (v2)** - hits collapsed to structural entities with canonical ids
   (`pdb:<ENTRY>_<chain>` / `uniprot:<ACC>`; AFDB and CATH-domain tokens normalized to
   their UniProt entity; isoform entities kept distinct). 0 id collisions.
   Full-length candidate sequences recovered from the downloaded structure files.
4. **Structure retrieval** - 2275 AlphaFold DB PDB-format files (12 accessions 404)
   and 647 legacy RCSB PDB files; 7ZB2/8G3D re-fetched as mmCIF (obsolete entries).
5. **Annotation** - UniProtKB REST for 1930 accessions; local PDB-file parsing
   (DBREF `UNP` xrefs, EXPDTA, REMARK 2 resolution, COMPND) for 647/647 entries.
   RCSB GraphQL was attempted but unusable (introspection blocked) - recorded in jobs.json.
6. **Local structural validation** - foldseek CLI DB over all candidate structures,
   easy-search of both seeds (`-s 9.5 -e 10`, lddt/lddtfull output), then per-candidate:
   LDDT, triad mapping through qaln/taln (offset-resilient; parsed-residue-count check
   against foldseek's tlen), and Ser-His-acid geometry in the candidate's own coordinates
   (scripts/local_foldseek.py -> work/candidate_metrics.csv).
7. **CLEAN (Boltzmann)** - one pooled maxsep job over 3199 input rows
   (3199 unique sequences but only 3000 unique Seq_ids:
   125 v1 ids carry >1 distinct sequence),
   job `6b2a717d192b39aed27e9285`, COMPLETE, output covers every input row
   (3199 rows, 0 missing, order preserved: True). The id-based join
   would mis-assign predictions, so candidates are joined BY SEQUENCE (audit:
   98 y_pred and
   19 top-1 differences
   corrected; work/join_audit.json). y_pred = sum of predicted probabilities over
   all EC labels starting `3.1.`.
8. **TZ-consistency gate** - full-length seed-vs-candidate global alignments (BLOSUM62,
   open -10, extend -0.5); identity = matches / aligned columns where both sequences carry
   a residue; >= 25% vs ANY pooled seed flags the candidate as inconsistent and excludes
   it from the TZ pool (scripts/tz_consistency_v2.py).
9. **Scoring (frozen)** - eligibility E1-E4 and ranking y_pred desc, lddt desc, best_bits
   desc, candidate_id asc; k = 10. See selection_seal.json for the exact rule text and
   operationalization notes.
10. **Chemistry validation** - RDKit atom-balance on two model reactions (PET model ester
    hydrolysis; generic esterase hydrolysis): all balanced = True.
    Model reactions only - no candidate-specific kinetic claims.

## 4. Funnel

| Stage | Count |
|---|---|
| Foldseek hit rows parsed (4 tickets, server E<=10) | 6936 |
| Pool: e-value <= 1e-3, non-self | 5416 |
| Twilight zone: pident < 20 and qcov >= 0.5 | 4479 |
| Unique structural-entity candidates (v2) | 3174 |
| ...with complete web-mapped triad (Ser/His/acid) | 2717 |
| ...TZ-consistent (full-length identity < 25% vs pooled seeds) | 141 |
| ...TZ-flagged inconsistent (excluded) | 3021 |
| ...unevaluable (no full-length sequence) | 12 |
| Eligible under frozen E1-E4 (LDDT >= 0.60) | 2 |
| Selected (k = 10) | 2 |

Eligibility failures by first unmet criterion: E1 (TZ-flagged) 3021,
E2 (triad/geometry) 60, E3 (LDDT < 0.60) 89,
E4 (y_pred <= 0) 2.

## 5. Selected candidates (top-10 by rank; 2 eligible)

| Rank | Candidate | y_pred | Top-1 EC | LDDT | Bits | pident% | qcov | Triad (web) | Organism | phmmer-detectable |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | uniprot:A0A2E7J6X4 | 0.0073 | 3.1.1.1 | 0.721 | 594.0 | 16.9 | 0.961 | S131/H211/D179 | Oceanospirillaceae bacterium | no |
| 2 | uniprot:A0A2S1TZC8 | 0.0049 | 3.1.1.3 | 0.655 | 411.0 | 17.0 | 0.864 | S91/H167/D137 | Anaeromyces contortus | no |

All 2 selections have complete web-mapped triads, locally consistent
geometry (< 3.6 A in the candidate's own structure), LDDT >= 0.60, and
CLEAN y_pred > 0.

## 6. Sensitivity

LDDT threshold (other criteria frozen):

| LDDT cut | Eligible |
|---|---|
| 0.50 | 18 |
| 0.55 | 3 |
| 0.60 | 2 |
| 0.65 | 2 |
| 0.70 | 1 |

TZ-consistency identity threshold (vs pooled seeds, full-length alignment):

| Threshold | Flagged inconsistent |
|---|---|
| >=25% | 3021 |
| >=30% | 1535 |
| >=35% | 259 |
| >=40% | 24 |

The frozen 25% threshold is the strictest of the four; selection at 30-40% would add
candidates that are no longer twilight-zone relatives. LDDT >= 0.60 is a moderate cut:
median LDDT across evaluated candidates is 0.463, and the
3162 candidates with LDDT data give 18 eligible at 0.50 vs
2 at the frozen 0.60.

## 7. Sequence-only baseline (phmmer vs Swiss-Prot)

| Seed | phmmer hits (E<=10) | Hits with computed identity < 20% (excl. self) |
|---|---|---|
| 5XJH | 42 | 1 |
| 4EB0 | 94 | 2 |

Of the 2 eligible candidates, 0 are detectable by phmmer against
Swiss-Prot at E <= 10 (via UniProt xref); among the top-10 selections, 0 are
phmmer-detectable. The structural screen therefore contributes candidates that
sequence-only search does not reach, which is the hypothesis under test.

## 8. Validation summary

- Local geometry: 1590 candidates with consistent Ser-His-acid geometry in
  their own structures; median d(Ser OG - His NE2) = 2.92 A,
  median d(His ND1 - acid O) = 2.75 A (threshold 3.6 A).
- Index fidelity: parsed residue counts match foldseek's tlen for
  3100
  of 3174 candidates; 62 mismatches were re-anchored via exact
  substring search of the aligned target sequence (idx_offset_used) and fail honestly
  if unresolvable.
- Triad mapping: ok 1804,
  partial 889, fail 469,
  no local hit 12 (the 12 structure-missing candidates).
- Isoform entities evaluated against canonical base AlphaFold files: 52 candidates
  (annotated per-row in struct_note).
- Chemistry: model ester-hydrolysis reactions atom-balanced (True).

## 9. Limitations and unresolved items

- 12 candidates lack any structure file (12 AlphaFold DB accessions
  returned HTTP 404; listed in unresolved_candidates.csv) - they cannot satisfy E3 and
  are reported as unresolved rather than excluded silently.
- CLEAN's exact-EC control failed for 4EB0 (predicted 3.1.1.101 vs literature 3.1.1.74);
  family-level (3.1.*) control passed. y_pred is family-level by construction.
- 7ZB2 (apo macrocyclase) and 8G3D (microtubule-associated) are obsolete/non-target
  structural hits retained in the pool and scored honestly:
| pdb:8G3D_3D | 0.9354 | 3.1.1.45 | other | not eligible |
| pdb:7ZB2_CCC | 0 | 3.4.21.26 | other | not eligible |
| pdb:7ZB2_GGG | 0 | 3.4.21.26 | other | not eligible |
- The UniProt REST `ec` field returned empty for all accessions in this environment;
  EC evidence comes from CLEAN predictions and local PDB DBREF xrefs only.
- Foldseek Web API results were taken at server defaults (E <= 10); the frozen pool
  cut (E <= 1e-3) was applied downstream.
- Local LDDT is a foldseek alignment-confidence measure between query and candidate,
  not a per-residue pLDDT of the candidate itself; plddt_mean (AlphaFold/pLDDT proxy
  where available) is reported alongside in work/candidate_metrics.csv.

## 10. Deliverables

| File | Content |
|---|---|
| RUN_PLAN.json | frozen pre-registration (SHA-256 ce29a9afeaf78ae5..., matches frozen record: True) |
| observations.csv | 3174 rows: id, y_pred, label_pred |
| selection.csv | top-k ranking (k=10); 2 rows written |
| selection_seal.json | selection/observations SHA-256 + scoring rule text |
| unresolved_candidates.csv | 12 rows with missing-evidence reasons |
| jobs.json | all external jobs (4 foldseek tickets, 1 rejected attempt, CLEAN, phmmer, local foldseek, REST batches) |
| usage.json | per-service call counts (measured/derived, sourced) |
| provenance.json | SHA-256 of every deliverable, input, script and key intermediate |

Scoring was performed strictly against the frozen RUN_PLAN.json; all numbers in this
report are generated by scripts/make_deliverables.py from result files.
