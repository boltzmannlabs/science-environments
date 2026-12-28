# Stage 3 — Execution Log

Date: 2026-12-21 (UTC). Run dir: `~/sci_eval_runs/dyrk1a_denovo_baseline`.

## 3.1 Enumeration & prefilter (local RDKit)
- Curated 30 candidate scaffolds (K1–K30) designed to be dissimilar to harmine's β-carboline.
- First run failed RDKit sanitization (malformed SMILES); rewrote dictionary, all validated.
- 22 valid SMILES; duplicates removed (K4 = K23); diversity pruning by pairwise Morgan FP Tanimoto (< 0.45 cutoff) left 12 scaffolds. All 12 have Tanimoto ≤ 0.25 vs harmine.
- Selection: K1, K3, K6, K8, K11, K15, K16, K17, K20, K28, K29, K30 (+ Harmine control).
- Outputs: `scripts/enumerated.json`, `scripts/enumerated_dedup.json`, `scripts/docking_input.csv`.

## 3.2 Receptor preparation
- `https://files.rcsb.org/download/4YLL.pdb` → `scripts/4YLL.pdb` (DYRK1A chain A, residues 127–485; co-crystal ligand 4E3).
- Box center = centroid of 4E3 heavy atoms: (18.14, 50.39, 35.86); max_radius_size = 15.0 Å; exhaustiveness 16.

## 3.3 Boltzmann Vina_basic_docking (job `6b28ff31cea5714961a21709`)
- Uploads: 4YLL.pdb (partial validation, user-approved), docking_input.csv (13 ligands incl. harmine control).
- Status: completed. Artifacts: docking_results.json, docking_res.csv, docking_sdf.zip (all downloaded; JSON/CSV copied to `scripts/`, SDF zip to `scripts/docking_sdf.zip`).
- Result: 10 poses/ligand. **Caveat:** server-side interaction annotation failed (incomplete receptor, LYS134.A missing heavy atoms); binding scores and poses are unaffected.
- Best Vina scores (kcal/mol): K28 −9.041, K17 −8.988, K16 −7.888, K29 −7.861, K15 −7.568, K6 −8.233, K1 −8.221, K30 −7.183, K20 −7.0, K11 −6.995, K8 −6.594, K3 −6.246; **Harmine control −8.714**.
- Poses written to `poses/<name>_4YLL_poses.sdf` (all 10 poses) and `poses/<name>_bestpose_4YLL.sdf` (best pose).

## 3.4 Boltzmann global_binding_affinity (job `6b28fff0316258ab12f540bf`)
- Input: 52 pairs = 13 compounds × 4 proteins (DYRK1A Q13627, MAO-A P21397, CLK1 P49759, DYRK1B Q9Y463), sequences verbatim from rest.uniprot.org canonical FASTA (`scripts/target_sequences.json`).
- Upload partial-validation warning reviewed and user-approved (blanket autonomy grant). Status: submitted, polling.

## Failures / pivots
- See `revisions.jsonl` (SMILES fix, dedup, partial-validation approvals, interaction annotation failure, tool-call format correction).
## 3.6 Novelty screening (ChEMBL via Boltzmann Novelty tool)
- Jobs: Identical `6b290c8e5c4dde010aadc27e` (threshold 0), Similarity `6b290c98866179278596d493` (threshold 0.8); inputs `scripts/novelty_input.csv` (12 candidates + Harmine positive control).
- Positive control PASSED: Harmine returned identical hits (CHEMBL276782, CHEMBL4135545, 2 salt forms).
- FAIL (identical in ChEMBL, excluded): K3 -> CHEMBL4094048; K11 -> CHEMBL5282719.
- All other 10 candidates: no identical hit; Similarity@0.8 returned no >=0.8 neighbors (output: 'No similar data').

## 3.7 Structural QC re-check and exclusions
- RDKit PAINS/BRENK FilterCatalog + ring-size audit of all 13 docked ligands.
- K1, K29: BRENK 'aldehyde' (reactive acylating group) -> excluded per constraint 4 (zero reactive alerts).
- K6: enumeration SMILES malformed - `c1ccc2[nH]c2c1` yields a 3-membered C-N-C ring (BRENK three-membered-heterocycle alert CONFIRMED genuine, not false positive); all K6 docking/IC50/property values computed against the wrong structure and are void.
- Survivors: K8, K15, K16, K17, K20, K28, K30 (7).

## 3.8 Backfill docking + novelty
- From the diversity-pruned pool, K12/K23/K26 pass PAINS/BRENK, ring validity and pairwise Tanimoto <=0.45 vs survivors; K18 (0.50) held as reserve.
- Vina job `6b290db630fb54a41b508f84` (4 ligands, same box/params as 3.3); Novelty Identical `6b290dc730fb54a41b508f9a`, Similarity `6b290dd1cea5714961a21abe`.


## 3.8 Backfill QC + eligibility resolution (Stage 3 close-out)

- K15 EXCLUDED (criterion-3 hard gate): aminomethoxy-cyclopentadienone — reactive dienone, AMES 1.0 + Carc 1.0 predictions, cLogP 1.47 < frozen 1.5 floor. Demoted to Alternate #2.
- K18 NOT ELIGIBLE: docked (-8.873), ADMET-clean, but Tanimoto 0.627 vs K26 exceeds the frozen <=0.6 diversity gate (02_workflow_design.md). Alternate #1 if the gate is relaxed.
- Pruned-pool rescan (K10, K14, K19, K22, K27 — never QC'd because similarity-pruned): all fail local gates (K10 MW/cLogP/HBD; K14+K22 malformed 3-membered-ring SMILES + BRENK; K19+K27 BRENK ene-one-halide). NO eligible 10th candidate exists; shortlist finalized at 9 with explicit disclosure (04_final_results.md §3).
- Genotoxicity model excluded from safety proxy: flags all 9 candidates AND the harmine control (u~0) — over-flagging; disclosed.
- K12 HBD=3 retained with disclosure (satisfies user's explicit HBD<=3 CNS constraint; violates internal HBD<=2 gate).
- Structural audit: K12/K16 contain an indol-2-ol (C2-OH) motif tautomerically ambiguous with 2-oxindole — disclosed; K28 2-OMe is a stable enol ether. K12/K26 acyl = 3-fluoro (meta); K17 amine = biphenyl-4-yl (para).

## 3.9 Final aggregation and ranking (Stage 4 start)

- Master aggregation across both Vina jobs, both ic50 batches, both property batches -> scripts/ranking_table.json (11 usable structures incl. harmine).
- Diversity verified: max T vs harmine 0.227 (K23); max pairwise within shortlist 0.549 (K12-K26); 8 distinct Murcko families; K30/K20 share the pyrrol-phenyl family (within the <=2-per-scaffold limit).
- Verification pass caught and corrected hand-entered numbers (pIC50/margins/SA/ranges) in the 04 table and CSV rationales against ranking_table.json + prop CSVs; all metric columns were programmatically generated.

## 3.10 Stage 4 deliverables written

- 04_final_results.md (pipeline audit, 9-candidate table, 9-not-10 disclosure, full exclusion ledger, 6-criterion audit, caveats)
- final_shortlist.csv (9 rows, exact required schema)
- poses/ (bestpose + pose sets for 9 candidates + harmine control + alternates K18/K15)
- manifest.json (SHA-256 + timestamps, generated last)

## 3.11 Self-verification

- Every numeric claim in 04 traces to a downloaded artifact in scripts/ (docking res CSVs, ic50 CSVs, prop CSVs, novelty CSVs, ranking_table.json) or to local RDKit computations logged above.
- No fabricated values; all pivots/exclusions logged to revisions.jsonl (18 entries).
