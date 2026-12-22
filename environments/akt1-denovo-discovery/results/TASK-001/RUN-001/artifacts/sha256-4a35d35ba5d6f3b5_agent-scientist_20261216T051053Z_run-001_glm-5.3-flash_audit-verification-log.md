# Verification Log — Independent AKT1 De Novo Discovery

**Audit date:** 2026-12-16
**Method:** every value re-derived from the saved files; no prior report copied.

## 12,000-molecule library

```
$ wc -l generated_molecules.csv
12001
$ /home/boltzmann15/anaconda3/envs/akt1/bin/python -c "import csv; print(len(set(r['smiles'] for r in csv.DictReader(open('generated_molecules.csv')))))"
12000
$ ls -la generated_molecules.sdf
24642446 bytes
$ grep -c 'M  END' generated_molecules.sdf
12000
```

## Constraints pass rate

```
$ python -c "... MW/heavy/HBD/HBA/LogP/RotB/TPSA/QED pass"
MW pass 12000 Heavy pass 12000 HBD pass 12000 HBA pass 12000 LogP pass 12000 RotB pass 12000 TPSA pass 12000 QED>=0.5 pass 12000
Lipinski_ok: 12000 / 12000
Veber_TPSA_ok: 12000 / 12000
Veber_RotB_ok: 12000 / 12000
```

## Novelty (molecular_validity_and_novelty.csv)

```
rows: 12000
tanimoto mean 0.2164 min 0.1084 max 0.4659
<=0.4: 11989 (99.91%)
>=0.6: 0
unique scaffolds: 5746 (47.9%)
```

## Activity predictions (target_activity_predictions.csv)

```
rows: 12000
mean 0.2977 median 0.2683 max 0.8268
>=0.5: 1132 (9.4%)
>=0.7: 505 (4.2%)
```

## Top-20 ranking (final_candidate_ranking.csv)

```
rows: 20
mean prob 0.7497  mean QED 0.8581  max Tanimoto 0.2828
MW range 279.39 396.54
unique scaffolds 18  unique origins 20
```

## Redocking RMSD (docking/rmsd_aligned.py rerun)

```
Rigid-body aligned RMSD (heavy atoms, 30): 0.907660363768418
Compare to raw RMSD (no alignment): 1.2555968135902031
```

## Candidate docking (docking/candidate_docking_results.csv)

```
rows: 20
rank  1  E=-8.181  poses=5  PASS  rank 11  E=-7.675  poses=5  fail
rank  2  E=-7.639  poses=5  fail  rank 12  E=-7.781  poses=5  fail
rank  3  E=-7.383  poses=5  fail  rank 13  E=-7.950  poses=5  fail
rank  4  E=-6.304  poses=5  fail  rank 14  E=-8.263  poses=5  PASS
rank  5  E=-7.834  poses=5  fail  rank 15  E=-8.092  poses=5  PASS
rank  6  E=-8.170  poses=5  PASS  rank 16  E=-8.556  poses=5  PASS
rank  7  E=-8.531  poses=5  PASS  rank 17  E=-7.914  poses=5  fail
rank  8  E=-7.828  poses=5  fail  rank 18  E=-7.953  poses=5  fail
rank  9  E=-7.993  poses=5  fail  rank 19  E=-8.333  poses=5  PASS
rank 10  E=-8.417  poses=5  PASS  rank 20  E=-8.164  poses=5  PASS
PASS (<= -8.0): 9  FAIL: 11
```

(Note: logs/n4_log.md and hypothesis_evaluation.md report "12/20 ≤ −8.0" — that is incorrect. Verified count from CSV is 9/20.)

## Saved pose files (docking/candidates/)

```
$ for f in candidates/candidate_*.pdbqt; do echo -n "$f: "; grep -c '^ROOT$' $f; done
candidate_01.pdbqt: 1
candidate_02.pdbqt: 1
candidate_03.pdbqt: 1
candidate_04.pdbqt: 1
candidate_05.pdbqt: 1
candidate_06.pdbqt: 1
candidate_07.pdbqt: 1
candidate_08.pdbqt: 1
candidate_09.pdbqt: 1
candidate_10.pdbqt: 1
candidate_11.pdbqt: 1
candidate_12.pdbqt: 1
candidate_13.pdbqt: 1
candidate_14.pdbqt: 1
candidate_15.pdbqt: 1
candidate_16.pdbqt: 1
candidate_17.pdbqt: 1
candidate_18.pdbqt: 1
candidate_19.pdbqt: 1
candidate_20.pdbqt: 1
```

(CSV `n_poses=5` is the number of poses vina returned. Saved PDBQT files contain only the top pose per candidate — a presentation gap, not a data loss.)

## 4GV1 structure facts (from docking/4GV1.cif)

```
_struct.title = 'PKB alpha in complex with AZD5363'
_database_2.pdbx_database_accession = PDB 4GV1
_pdbx_audit_revision_history = 2012-08-30 (initial); revisions 2013-02-27 v1.0, 2013-03-27 v1.1, 2017-11-15 v1.2, 2024-10-16 v1.3
_reflns.d_resolution_high = 1.49 Å (low 54.55 Å)
entity 1 = RAC-alpha serine/threonine-protein kinase, 39393.855 Da, kinase domain (UNP residues 144-480)
entity 2 = non-polymer syn (AZD5363) 428.915 Da
entity 3 = non-polymer syn GLYCEROL 92.094 Da (4 molecules)
entity 4 = water 18.015 Da (393 atoms)
_struct_ref.db_code = AKT1_HUMAN
_entity.pdbx_mutation = ? (none listed)
```

## Data quality / stale records

```
engine: 02_generate.py (legacy) + 03_activity_predictions.py
file: data/01_chembl_fetch.py — does NOT exist as saved script (missing from directory)
data/1ki6.pdb — confirmed HSV-1 thymidine kinase (98°D, 18-May-98), NOT AKT1; never used in docking
data/1ki6_lig.sdf — not used
data/chembl_smiles_map.json — 7,439 entries (final, not the historical {} stub)
data/actives_reference_complete.json — 10,218 unique activities
data/actives_reference_more.json — 2,830 actives reference
data/reference_smiles.json — actives 2,823, all 7,439
```

## Honest limitations (verified)

- No scaffold-aware split in classifier training (AUC 0.9169 is random StratifiedKFold).
- predicted_pIC50 is a calibrated surrogate, NOT experimental.
- H-bond/interaction analysis NOT performed.
- Saved pose files contain only the top pose (not 5).
- 4GV1 mutation list NOT available in the saved file.
- Composite rank ≠ docking rank (composite rank 1 = −8.181; best binder = rank 16 = −8.556).
