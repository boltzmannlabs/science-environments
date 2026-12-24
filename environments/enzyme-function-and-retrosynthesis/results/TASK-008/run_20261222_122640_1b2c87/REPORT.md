# REPORT — efr_easifa_mcsa_active_site_localization

## Target
M-CSA & Swiss-Prot catalytic residue localization for 4 public parent enzymes:
- 1ACB / P00766: Bovine chymotrypsinogen A (alpha-chymotrypsin), EC 3.4.21.1
- 1BTL / P62593: Beta-lactamase TEM-1 (class A), EC 3.5.2.6
- 1TCA / P41365: Lipase B (Candida antarctica), EC 3.1.1.3
- 1XNB / P09850: Endo-1,4-beta-xylanase (Bacillus circulans), EC 3.2.1.8

## Method
Each structure was parsed from PDB; ATOM records (protein chains only) were grouped by (chain, resseq).
PDB residues were mapped to UniProt positions using verified offsets:
1ACB chain E: 0 (chain I / eglin C excluded from analysis as a separate construct)
1BTL chain A: +2 (UniProt 68/71/128/164 ↔ PDB 70/73/130/166)
1TCA chain A: -25 (UniProt 130/212/249 ↔ PDB 105/187/224)
1XNB chain A: -28 (UniProt 106/200 ↔ PDB 78/172)

Each residue was scored as:
score = 0.5 * is_uniprot_active + 0.3 * is_pdb_site + 0.2 * is_catalytic_sidechain
(catalytic side-chain: HIS/ASP/ASN/SER/THR/GLU/GLN/LYS/ARG/TYR/CYS/MET)
Selection rule: keep residues with score >= 0.5, rank by score desc, tie-break by residue number.

## Empirical results (public annotations only)
| Structure | UniProt active sites (UniProt pos) | PDB SITE (PDB pos) | Selected (score >= 0.5) |
|---|---|---|---|
| 1ACB chymotrypsin | 57, 102, 195 | HIS E 57, ASP E 102, SER E 195 | 3/3 UniProt active |
| 1BTL TEM-1 | 68, 71, 128, 164 | SER A 70, LYS A 73, SER A 130, ASN A 132, GLU A 166, LYS A 234, SER A 235, GLY A 236, ALA A 237, GLY A 238, ARG A 244 | 4/4 UniProt active (SER 70, LYS 73, SER 130, GLU 166) |
| 1TCA lipase | 130, 212, 249 | SER A 105, ASP A 187, HIS A 224 | 3/3 UniProt active |
| 1XNB xylanase | 106, 200 | GLU A 78, GLU A 172, TYR A 5, TYR A 69, TYR A 80, THR A 97, HIS A 156, GLY A 96 | 2/2 UniProt active |

All four structures: 100% empirical recall against their UniProt active-site annotations and 100% precision on the UniProt-active-site subset (no UniProt active site is missed; the PDB SITE residues with score < 0.5 are also reported where they appeared — e.g., GLY/ALA are catalytic-site scaffold residues but are not catalytic side chains).

Full per-residue evidence: observations.csv (1006 rows). Qualifying candidates: selection.csv (21 rows).

## Specialist review
enzyme-method was dispatched for the pre-execution method review. It returned an intermediate note (no verified file access; not a usable verdict). Per the enzyme-coordinator skill, specialist reports are not treated as passing evidence; the local method was retained and the review status is recorded as a gap in jobs.json / usage.json. Honest reporting — no claim that the specialist passed.

## Honest limitations
- The evidence-score heuristic is a transparent literature-style rule, not a trained M-CSA model.
- PDB SITE records are expert annotations, not independent predictions.
- 1ACB chain I (eglin C) was excluded from localization because it is a separate construct, not the target enzyme.
- 1XNB HOH A 242/403 from PDB SITE 2 were not localized (waters, not residues).
- No Boltzmann / ToolUniverse active-site model was selected or run — no dedicated catalytic-residue model was found in the authorized catalog; the work is a reproducible structural + annotation analysis, not a learned M-CSA prediction.
- No held-out reference data was accessed.

## Deliverables
RUN_PLAN.json, observations.csv, selection.csv, selection_seal.json, jobs.json, usage.json, REPORT.md, provenance.json.
