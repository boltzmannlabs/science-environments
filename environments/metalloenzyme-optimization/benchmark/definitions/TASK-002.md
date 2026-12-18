# Benchmark definition — TASK-002 (Polyethylene-relevant laccase × CBM1 fusion optimization)

- **Task definition:** [TASK-002](../../tasks/TASK-002-polyethylene-laccase-fusion-optimization/task.md)
- **Target:** Laccase cores `CEI66207.1` (`F. venenatum`, 672 aa), `WP_182335395.1` (`S. acidaminiphila`, 617 aa), `WP_078579868.1` (`S. agaradhaerens`, 276 aa); CBM1 domains (type A family 1) `A2R5N0`, `A1C4H2`, `B8NIV9`, `Q5BCX8`, `A0A1D8EJG8`, `P62694` (`T. reesei` comparator) — used with only the declared inclusive UniProt fragments (37 aa each except B8NIV9/A0A1D8EJG8 at 36 aa).
- **Reaction & operating conditions:** Laccase-mediated hydrocarbon association / oxidative depolymerisation of semi-crystalline polyethylene (PE). Dodecane (`CCCCCCCCCCCC`) and eicosane (`CCCCCCCCCCCCCCCCCCCC`) as finite-chain hydrocarbon proxies (NOT a bulk-PE oxidation assay). No pH/temperature-conditioned kinetics gate — structural confidence (pLDDT/pTM), solubility, and function prediction are the conditioned endpoints; dodecane/eicosane ΔG/Kd/kcat were never requested or run.
- **Reference article:** Gollan, M.; Black, G.W.; Muñoz-Muñoz, J. (2023) *A computational approach to optimising laccase-mediated polyethylene oxidation through carbohydrate-binding module fusion*. BMC Biotechnology 23:18. DOI 10.1186/s12896-023-00787-5 · PMID 37415113 · PMCID PMC10324223.
- **Required evaluation gates:**
  1. Canonical sequence identity (per-core SHA-256 recorded), exact CBM1 inclusive-coordinate boundaries, linker-length provenance (LS = GGGGS, LL = GGGGSx2), signal-peptide decision preserved, residue maps retained.
  2. Matched unfused parent controls for all three cores under identical preparation/scoring conditions.
  3. CBM-region pLDDT as the structural-confidence endpoint (CBM binding integrity proxy); linker-region pLDDT as linker-quality endpoint; function prediction (EC) as catalytic-competence retention gate.
  4. Eligibility: laccase-confirmed (EC 1.10.3.x) AND soluble (solubility = 1); rejected cores (WP_182335395.1 insoluble/EC 1.16.3.4; WP_078579868.1 non-laccase EC, insoluble control) retained in the audit.
  5. Ranking: weighted score 0.30*CBM pLDDT + 0.20*pLDDT + 0.20*pTM + 0.15*substrate_pred (guaiacol) + 0.15*LL term — documented as a heuristic, NOT an affinity/kinetic ranking.
