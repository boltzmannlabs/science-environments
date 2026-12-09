# TASK-001 REPORT — TNF-α × IL-23 Tandem VHH Design

**Run ID:** RUN-20261203-001  
**Task ID:** TASK-001  
**Status:** Source-mapped panel verified and assembled; Boltz-2 structure predictions completed for all 9 complexes  
**Updated:** 2026-12-07

## Scope

TASK-001 asks to optimize domain order and linker architecture for a TNF-α × IL-23 tandem VHH and to compare complete constructs' binary binding PMFs under matched conditions, using the published Bai et al. 2022 panel (Table 4 constructs, Table 5 ΔGbind values) as reference.

## What was done

- Verified the source paper (Bai et al. 2022, PMC9822835): Table 4 lists 7 constructs (Bsn1, Bsn2, Bsn3-1, Bsn4, Bsn5, Bsn6, Bsn7); Table 5 reports 9 ΔGbind values in kcal/mol for binary complexes (Bsn1+IL-23 −13.5; Bsn3-1+IL-23 −15.0; Bsn1+TNF-α −14.0; Bsn2+TNF-α −13.0; Bsn3-1+TNF-α −35.0; Bsn4+TNF-α −12.5; Bsn5+TNF-α −17.5; Bsn6+TNF-α −21.0; Bsn7+TNF-α −15.0).
- Downloaded and checksum-verified the source structures: 5M2J (VHH2–TNF-α, chain A = TNF-α 139 aa, chain D = VHH2 115 aa) and 4GRW (IL-23 α/β, chain A = IL-23 α 130 aa, chain B = IL-23 β 293 aa, chain F = 37D5 125 aa).
- Reconstructed WT VHH2 (115 aa) and WT 37D5 (125 aa) from PDB records; confirmed the substitution positions (VHH2 E50, T53; 37D5 Y31, Y108) by coordinate lookup.
- Applied source-mapped substitutions (VHH2 E50M/T53F; 37D5 Y31W/Y108W) and Table 4 linkers (Bsn2 keeps the reported GGGSGGGGS spelling; Bsn3-1 vs Bsn3-3 distinguished).
- Built candidates.csv, sequences.fasta, metrics.csv, constructs_data.json; all constructs pass substitution-position and construct-boundary integrity checks.

## Published benchmark values (source observations, not recomputed)

Nine pairs, as listed above. Published values are source observations — not a fresh computation.

## Boltz-2 structure predictions (2026-12-07)

All 9 Boltz-2 structure prediction jobs completed successfully:
- 7 constructs × TNF-alpha (binary complexes): Bsn1, Bsn2, Bsn3-1, Bsn4, Bsn5, Bsn6, Bsn7
- 2 constructs × IL-23 (ternary: construct + p19 + p40): Bsn1, Bsn3-1

**Confidence scores (avg pLDDT):** All constructs show good confidence (79.3–85.3). Bsn6+TNF highest (85.3), Bsn4+TNF lowest (79.3).

**Artifacts:** PDB files extracted to `runs/TASK-001-tnf-il23-tandem-vhh-design/RUN-20261203-001/boltz2_results/`

**Note:** Boltz-2 predicts 3D structure, not binding affinity. Published PMF values (Bai et al. Table 5) remain the only binding-energy benchmark.

## What remains partial or not done

- No de novo umbrella sampling/WHAM simulation. The published PMF values are source observations. A matched re-computation would need GROMACS setup (force field, ions, water, window placement, pulling trajectory) and is not performed in this run — it would not match source protocol anyway.
- No new architecture variants proposed; new-design lineage remains source-mapped.
- Ternary/joint geometry is out of scope for binary PMF comparison; not claimed.
- Missing IL-23 combinations (Bsn2, Bsn4, Bsn5, Bsn6, Bsn7 × IL-23) remain unavailable; nine benchmark pairs only.

## Construct integrity

All seven source constructs pass: domain-order, linker-length and total-length validation; substitution positions preserved.

## Outcome

Source-mapped panel assembled and verified. Published reference values preserved as source observations; no computed ΔGbind values are claimed.
