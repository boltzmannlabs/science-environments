# TASK-004 — Zinc carbonic anhydrase (NtCA) stability screen

## Target and identity
- RefSeq `WP_084275285.1` (`Nitratiruptor tergarcus` α-CA precursor; homodimer; mitochondrial precursor position H90 = mature H89)
- 249 aa, sha256 `6de8cc7c8638bb5c1e0494fc97e4a204ac6e10072cbc69e98d798dd678b92eba` (verified)
- Reaction: CO2 + H2O ⇌ HCO3- + H+; Zn(II)-dependent metalloenzyme (homodimer)
- Precursor-to-mature boundary: signal peptide 1–29 trimmed; mature chain starts at position 30 (WP numbering)
- Structural parent: 6EKI chain A (53.9% identity to NtCA), renumbered to WP positions 30–249 (219 residues, 1 gap at WP pos 168)
- Zn site: H115 / H117 / H134 with catalytic water (HOH res 711, 2.95 A from Zn)
- Structure template has 2 Zn atom lines but only 1 in chain A (verified in template); other 6 chains in 6EKI are crystal-packing copies, not a biological dimer

## Methodology
- Screen 1 (single): parent saturation scan, ThermoMPNN_agent mode=single, chain=A, threshold=10.0, batch_size=256, threshold=10.0 → doc_id 6b2366b58ca12fe4cf9c58ee (976 s)
- Screen 2 (double): parent-only epistatic scan, mode=epistatic, chain=A, threshold=2.0, distance=6.0 Å, batch_size=256 → doc_id 6b2371268ca12fe4cf9c5b39 (27 s)
- All inputs frozen (immutable bytes preserved).

## Results — singles
- 204 designed single substitutions, all with ddG. 41 stabilizing (ddG < 0); 171 destabilizing.
- Top single: A_N216D (N216D) −0.665 kcal/mol; A_F109Y (F109Y) −0.657; A_C52A (C52A) −0.610; A_E143Q (E143Q) −0.592; A_M63L (M63L) −0.521
- Self-substitution controls: 10/10 = 0.0 (expected); random controls: mean +1.13, median +1.14
- Protected positions (Zn ligands H115/H117/H134; catalytic/proton shuttle H90/N88/K138/Y144/S199/F200/T201/T202/E207/V209/R210/W211): zero designed variants by construction
- Position 168 (D168, 6EKI gap): excluded from design space

## Results — doubles
- 165,832 epistatic doubles retained (≤6.0 Å Cα-Cα), 146,725 safe (no protected/gap); stabilizing 29,060 (ddG < 0)
- Top double (no top-5 filter): PA183L:GA184C —2.014 kcal/mol (3.84 Å); TA96L:QA113Y —1.988 (4.98 Å); KA93L:YA114W —1.977 (5.81 Å)
- Top double containing one of the 5 best singles: P108C:F109Y —1.481 kcal/mol (3.84 Å)
- Top double involving N216D: KA215L:NA216C —1.022 kcal/mol (3.83 Å)
- The 5 top single candidates (N216D, F109Y, C52A, E143Q, M63L) span >7 Å Cα-Cα; no top-5 pair qualifies in the ±6 Å epistatic window

## Preservation and honesty notes
- No native dimer assembly was built. 6EKI 6-chain assembly has no biological dimer definition (crystal-packing contacts: A-C, B-D ~4.8 Å; B-F, C-E ~4.0 Å). SWISS-MODEL dimer was not used.
- Zinc ligands: all 3 present (H115 2.18 A, H117 2.08 A, H134 2.11 A); catalytic water: 2.95 A from Zn
- All 5 top-5 single variants span >7 Å Cα-Cα (outside epistatic window); top doubles span ≤5.81 Å.
- Every double prediction is sensitive to the template's 53.9% identity to NtCA; all values are indicative, not validated thermostability or activity predictions.
- No replicate runs; single-run measurements; epistatic = a single-chain structural-geometry prediction.
- No dimer-interface preservation scan was run (no dimer assembly available)
- Single-mutant ddG values are from the parent scan, not computed on mutants

## Artifacts produced (results/)
- parent_inputs.json — RefSeq metadata, sequence hash, numbering, Zn-site, reaction
- designed_sequences.fasta — parent + top 5 single + top 5 double candidates
- variant_manifest.csv — 228 rows with ddG, eligibility, exclusion reasons
- metrics.json — matched ΔΔG, preservation, uncertainty
- shortlist.csv — 40 rows (20 single rank + 20 double rank)
- doubles_rank.csv — top 50 doubles
- benchmark_comparison.csv — 9 PASS/PARTIAL rows
- structures/ — parent + 5 top single variants + residue map
- report.md (this file)
- parent_scan_full.csv — full parent saturation scan (4380 rows)
- ddg_screen_results.json — intermediate

## Open items (not done this run)
- Dimer-interface preservation scan (no native dimer assembly)
- Dimer-assembly-aware re-ranking (needs a dimer template; not available)
- Replicate measurements (no replicate infrastructure)
