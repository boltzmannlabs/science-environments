# Task 2: Agent Scientist vs reference — Polyethylene-relevant laccase × CBM1 fusion optimization

[Benchmark definition](../../../definitions/TASK-002.md) · [Reference data](../../../reference_data/TASK-002/reference.md)

## Runs included

| Run ID | Mode | Execution status | Scientific outcome | Files |
| --- | --- | --- | --- | --- |
| `run_001_pe_laccase_cbm1_fusion_20261208_131132` | Agent Scientist (Boltzmann MCP structure prediction, enzyme solubility/substrate-pred/function/pHPred/tmPred) | `completed` (all stages ran; 75/75 structures returned; no failures) | `Partial / not a demonstrated improvement` — best eligible core/fusion is `CEI66207.1_P62694_Cterm_LL` (heuristic score 0.784); no affinity/kcat claims; no PE-oxidation evidence | [REPORT.md](../../../../results/TASK-002/run_001_pe_laccase_cbm1_fusion_20261208_131132/REPORT.md) · [fusion_ranking.json](../../../../results/TASK-002/run_001_pe_laccase_cbm1_fusion_20261208_131132/artifacts/art086_boltzmann_20261210T164431Z_pe-cbm1_pe-laccase-cbm1_fusion_ranking.json) · [task002_all_results.csv](../../../../results/TASK-002/run_001_pe_laccase_cbm1_fusion_20261208_131132/artifacts/art087_boltzmann_20261210T164416Z_pe-cbm1_pe-laccase-cbm1_task002_all_results.csv) · [final_candidates.fasta](../../../../results/TASK-002/run_001_pe_laccase_cbm1_fusion_20261208_131132/artifacts/art085_boltzmann_20261210T164447Z_pe-cbm1_pe-laccase-cbm1_final_candidates.fasta) · [provenance.json](../../../../results/TASK-002/run_001_pe_laccase_cbm1_fusion_20261208_131132/provenance.json) |

## Quantitative comparison against benchmark criteria

| Benchmark criterion | Required / Reference | Observed | Outcome |
| --- | --- | --- | --- |
| Canonical core identity & CBM1 boundary provenance | per-core SHA-256 + inclusive-coordinate CBM fragments | Recorded in `inputs/raw/` (9 FASTA records, hashes) and `inputs/processed/cbm1_fragments.json` (fragment + source SHA-256 each); 75-construct FASTA hash `de0cc91…` recorded in provenance.json | **Pass** |
| Matched unfused controls (3) | one per core, under identical conditions | 3 controls in the CSV (CEI66207.1/WP_182335395.1/WP_078579868.1 `__control`), all with structure + solubility + function + pHPred; tmPred only for WP_078 (see below) | **Pass** |
| Screening coverage | full factorial: 3 cores × 6 CBM1 × 2 orientations × 2 linkers = 72 fusions + 3 controls = 75 | 75/75 rows in `task002_all_results.csv`; 75 unique predicted PDBs; 75/75 constructs have pLDDT/pTM; 24/75 carry CBM-region pLDDT | **Pass (75/75 structures returned, none dropped)** |
| Eligibility gate (laccase-confirmed + soluble) | EC 1.10.3.x AND solubility = 1 | 25/25 CEI66207.1 constructs (incl. control); 19/25 WP_078579868.1 (all non-laccase EC); 0/25 WP_182335395.1 (all insoluble, EC 1.16.3.4) | **Pass — 24 qualifying fusions all CEI-based** |
| CBM structural confidence (pLDDT proxy) | structural integrity of CBM domain | 24 qualifying constructs: CBM pLDDT 83.5–93.6 (mean 88.3 for LL); LL (10-mer) mean 88.3 vs LS (5-mer) mean 86.4 | **Pass (LL preferred)** |
| Linker / interface quality | linker-region pLDDT; flexibility | LL (10-mer) mean CBM 88.3 / linker ~32–38; LS (5-mer) mean CBM 86.4 / linker ~37–53 | **Pass (LL preferred)** |
| Catalytic competence (EC 1.10.3.x) | retained function prediction | CEI controls and 22/24 qualifying fusions predict 1.10.3.2 (laccase); 3/24 predict 1.10.3.3 | **Pass (CEI family)** |
| Hydrocarbon association ΔG / Kd / kcat | dodecane + eicosane, matched to parent, sign convention | **Not performed** (never requested or run; no docking; no kinetics) | **Not reached — no affinity evidence** |
| tmPred (thermal baseline) | 510-aa cap respected | Run only on the 25 WP_078579868.1 constructs (276–323 aa); CEI (>510, e.g. 672–719 aa) and WP_182 (>510, e.g. 617–654 aa) excluded by the cap | **Partial — WP_078 only; must not be used to infer CEI Tm** |
| Comparator vs reference article | article selected the SAME cores/CBMs | Article selected CEI66207, WP_182335395 (as MCO1), the five CBM1s (A2R5N0/A1C4H2/B8NIV9/Q5BCX8/A0A1D8EJG8); `P62694` retained as T. reesei comparator | **Pass — identical design set; method differs** |
| Methodological match to article | article used GGGGS(x3) hinges + DLKcat kcat and docking ΔG | This run used simple LS/LL linkers, no docking, no DLKcat kcat, no ΔG of any kind | **Fail (divergent) — not comparable in affinity magnitude** |
| PE-oxidation claim | articles state PE oxidation is a goal, not evidence | No PE-oxidation claim is made or supported | **Fail (no evidence)** |

## Four-stage-style outcome summary

- **Screening:** Completed — 75/75 structures, 75/75 results consistent with provenance hashes.
- **Eligibility:** Completed — 24 qualifying fusions, all CEI66207.1.
- **Ranking:** Completed — 24-entry heuristic ranking (`fusion_ranking.json`).
- **Outcome:** **Not a validated/demonstrated improvement.** Top candidate `CEI66207.1_P62694_Cterm_LL` (score 0.784; CBM pLDDT 93.6; pLDDT 86.0; pTM 0.845; soluble; 1.10.3.2; guaiacol substrate_pred 6.079; pHPred 7.00). This is a structural/confidence ranking, NOT an affinity or catalytic-activity improvement. The article itself found CBM1 fusions *detrimental* to laccase–PE association and recommended CBM2 domains; no evidence in this run supports the claim that any fused construct oxidises PE.

## Method divergence from the reference article (explicit)

| Aspect | Article (2023) | This run |
| --- | --- | --- |
| Linker | GGGGS(x3) hinges at both ends ("flexible", +30 aa) | LS = GGGGS (5-mer); LL = GGGGSx2 (10-mer) |
| Binding metric | Docking ΔG (kcal/mol) for dodecane + eicosane | None — no docking run |
| kcat | DLKcat prediction | None |
| Kd | Derived from ΔG | None |
| 4 cores | 4 (CEI66207, WP_182335395, novel Stenotrophomonas sp., WP_078579868) | 3 (CEI66207, WP_182335395, WP_078579868) — no novel Stenotrophomonas sp. core |
| Linker-length alternatives | No | LS vs LL (5-mer vs 10-mer) |
| Cooper-site fidelity | No Cu metallation | No Cu metallation |
| Intended claim | "CBM1 domains predicted to bind PE but detriment laccase–PE association" | "Structural confidence / EC-1.10.3.x retention" |

## Recommendation (unchanged from the run)

- Primary: `CEI66207.1_P62694_Cterm_LL` — laccase-confirmed (EC 1.10.3.2), soluble, best CBM-region pLDDT (93.6).
- Secondary (N-terminal placement, better thermal preservation in the 276-aa WT_078 subset): `CEI66207.1_Q5BCX8_Nterm_LS`.
- Do not extrapolate this ranking to PE binding, PE oxidation, or industrial performance. The article's own indication — CBM1 domains may detriment laccase–PE association and CBM2 domains are recommended instead — is not refuted by this run.
