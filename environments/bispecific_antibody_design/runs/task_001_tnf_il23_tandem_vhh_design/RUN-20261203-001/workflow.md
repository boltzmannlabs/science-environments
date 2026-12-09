# TASK-001 Workflow

**Task:** TASK-001-tnf-il23-tandem-vhh-design
**Run ID:** RUN-20261203-001
**Mode:** Reference reconstruction (source-mapped panel verification + benchmark table)

## Steps executed

1. **Source verification** — Pulled the source paper (Bai et al. 2022, PMC9822835). Extracted Table 4 (7 tandem VHH constructs with linkers/domain orders) and Table 5 (9 binary-complex ΔGbind values in kcal/mol). Captured Table 6 FoldX energies as cross-reference.

2. **Molecular inputs** — Downloaded 5M2J (VHH2–TNF-α, chain A = TNF-α 139 aa, chain D = VHH2 115 aa) and 4GRW (IL-23 α/β, chain A = IL-23 α p19 130 aa, chain B = IL-23 β p40 293 aa, chain F = 37D5 125 aa). SHA-256 checksums recorded.

3. **Sequence reconstruction** — Recovered WT VHH2 (115 aa) and WT 37D5 (125 aa) sequences from PDB records. Verified the substitution positions (VHH2 E50, T53; 37D5 Y31, Y108) by direct PDB coordinate lookup.

4. **Construct assembly** — Applied source-mapped substitutions (VHH2 E50M/T53F, 37D5 Y31W/Y108W) and Table 4 linkers. Bsn2 keeps the reported GGGSGGGGS spelling. Distinguished Bsn3-1 (VHH2-side (GGGGS)3) from Bsn3-3 (not in benchmark scope).

5. **Integrity checks** — All constructs pass substitution-position and construct-boundary validation (domain order, linker length, total length).

## Explicitly NOT executed (scope/limits)

- No de novo umbrella sampling / WHAM simulation: the source paper reports PMF/ΔGbind from GROMACS-based umbrella sampling with WHAM analysis. Reproducing this would require a full GROMACS setup (force field, ion/water models, window placement, pulling trajectory), which is outside the current environment's installed tools and would not match matched controls for a fair benchmark. The published Table 5 values are preserved as published observations, not recomputed.
- No de novo linker redesign: new-design lineage is preserved as source-mapped controls; no new architecture variants are proposed in this run (new variants require a declared extension).
- Ternary/joint geometry is out of scope for binary PMF comparison and is not claimed.

## Nine benchmark pairs

The 9 Table 5 pairs are the source-mapped nine construct–antigen pairs. Missing IL-23 combinations (Bsn2, Bsn4, Bsn5, Bsn6, Bsn7 × IL-23) are reported as not available.

## Outcome

Source-mapped panel, sequences, construct tables and published comparisons are assembled and verified. Published values are preserved as published observations; no new computed PMF/ΔGbind values are claimed.
