# Benchmark definition — TASK-004 (Zinc carbonic anhydrase stability)

- **Task definition:** [TASK-004](../../tasks/TASK-004-zinc-carbonic-anhydrase-stability/task.md)
- **Target:** `NtCA` from *Nitratiruptor tergarcus* (`WP_084275285.1`, 249 aa, HOMODIMER)
- **Reaction & operating conditions:** CO₂ + H₂O ⇌ HCO₃⁻ + H⁺; homodimeric Zn(II) α-carbonic anhydrase; no pH/temperature-conditioned experimental gate — parent-relative folding ΔΔG is the only conditioned endpoint
- **Reference article:** Manyumwa, C.V.; Zhang, C.; Jers, C.; Mijakovic, I. (2024) *Alpha Carbonic Anhydrase from Nitratiruptor tergarcus Engineered for Increased Activity and Thermostability.* Int. J. Mol. Sci. 25:5853. DOI 10.3390/ijms25115853.
- **Required evaluation gates:**
  1. Canonical RefSeq sequence identity, precursor-numbering consistency, structure template and residue map (6EKI chain A renumbered; signal peptide start = 30; gap at WP 168).
  2. Matched parent + variant ΔΔG on identical template/context; zinc-site retention (H115/H117/H134); catalytic water (2.95 Å); zero designed variants at protected positions.
  3. Preservation gates: Zn ligands, catalytic/proton-transfer residues, dimer-interface geometry.
  4. Screen single substitutions before constructing compatible combinations; rebuild and reassess every combination.
  5. Fail-closed qualification: no variant without validated ΔΔG support; no extrapolation to experimental activity.
