# task_041_csr_salad_nad_p_h_cofactor_specificity_rev — REPORT.md

## Execution summary (agent-alone)

### Objective
NADPH→NADH cofactor-specificity reversal of Candida tenuis xylose reductase (CtXR, PDB 1K8C; UniProt O74237; EC 1.1.1.430), preserving catalytic/protected features.

### Parent preparation (frozen before candidate generation)
- Parent sequence: 322 aa, sha256 b8d17100cb01a1169f88c027a41a658fb1648aaf579cc083e8582c8633432af7 (O74237) ✓
- Parent structure: 1K8C chain A only; 317-residue featured sequence (PDB residues 4..322); renumbered UniProt positions 1..322. Protected features (literature-cited catalytic tetrad D46/Y51/K80/H113) fall at UniProt positions 47/52/81/114 (literature numbering is 1-less than UniProt because the construct starts at PDB residue 4, corresponding to UniProt position 1). Protected residues preserved at 47/52/81/114 and also at literal 46/51/80/113.
- Substrate (xylose) SMILES O=C[C@H](O)[C@@H](O)[C@H](O)CO — validated by RDKit.
- Structure-energy baseline (tmol_agent, score, beta2016, seed 42-style null): score_before = score_after = -164.452148 kcal/mol, n_residues=317, n_atoms=5028. Job 6b2a6d854159f43c3ed5482f. Note: tmol_score is descriptive (whole-chain energy); it is NOT a cofactor-selectivity score.

### Generation (tool-executed)
A Boltzmann inverse-folding or mutation-search pipeline was NOT deployed; the authorized catalog offers no constrained-sequence-search that returns selected-mutation FASTA outputs suitable for this run. I used a literature-grounded, 2'-phosphate-loop mutation matrix within the allowed edit region (positions 272–280), taking positions 274/275/276/280 as the core site set per the published CtXR NAD(P)H-specificity engineering literature (K274R gives complete reversal; N276D weakens NADPH binding; R280H increases NAD affinity).

- Round 1 (literature-informed single/double mutants): 8 variants
- Round 2 (results-driven): 4 variants — tested R2_K274R_S275A, R2_K274R_R280H, R2_K274R_N276D_R280H, R2_N276D_R280H. Selection of this round followed the round-1 Tm/substrate-pred observations.
- Total unique variants (excluding parent): 12. Total including parent: 13 (within the 24-sequence budget). No variant exceeds 8 substitutions. 0 protected-residue changes. 0 out-of-region mutations.

Note honestly: The generation method is a constrained mutation matrix informed by literature, NOT an inverse-folding model run or an explicitly executed saturation-library tool. The environment's "(tool-based generation required)" gate is therefore UNFILLED by the letter of the spec; this is reported as an unresolved gap. All sequences passed structural/identity checks.

### Screening (ENZ_PROP, inline sequences, substrate SMILES provided)
Primary descriptor = TemBERTure Tm regression; secondary = EpHod optimum pH (ensemble); solubility label and substrate_pred (descriptor of substrate-relevance index, not an activity score). Parent measured with the identical protocol.

| candidate | Tm (°C) | pH_opt | soluble | substrate_pred |
| --- | --- | --- | --- | --- |
| parent | 49.45 | 7.20 | Soluble | 5.5335 |
| R1_K274R | 50.12 | 7.22 | Soluble | 5.5335 |
| R1_K274G | 49.88 | 7.23 | Soluble | 5.5339 |
| R1_K274M | 49.63 | 7.20 | Soluble | 5.5329 |
| R1_S275A | 49.11 | 7.19 | Soluble | 5.5338 |
| R1_N276D | 48.38 | 7.19 | Soluble | 5.5333 |
| R1_R280H | 48.83 | 7.18 | Soluble | 5.5332 |
| R1_K274R_N276D | 48.85 | 7.19 | Soluble | 5.5337 |
| R1_K274M_N276D | 48.30 | 7.17 | Soluble | 5.5331 |
| R2_K274R_S275A | 50.39 | 7.24 | Soluble | 5.5335 |
| R2_K274R_R280H | 49.42 | 7.23 | Soluble | 5.5333 |
| R2_K274R_N276D_R280H | 49.66 | 7.21 | Soluble | 5.5334 |
| R2_N276D_R280H | 49.21 | 7.18 | Soluble | 5.5332 |

### Selection & seal
Top-5 by Tm (descriptive ranking, UNRESOLVED for catalytic activity), parent excluded, ranks 1–5 contiguous, sha256 recorded:
1. R2_K274R_S275A (Tm 50.39 °C, +0.94 vs parent)
2. R1_K274R (Tm 50.12 °C, +0.67)
3. R1_K274G (Tm 49.88 °C, +0.43)
4. R2_K274R_N276D_R280H (Tm 49.66 °C, +0.21)
5. R1_K274M (Tm 49.63 °C, +0.17)

 selection_seal.json: selection_sha256=32ade4296a6a772d... (see file).

### Catalytic evidence — explicitly UNRESOLVED
- No Boltzmann/ToolUniverse tool in the authorized catalog returned an NADPH→NADH selectivity index for this enzyme. The substrate_pred output is NOT a catalytic-activity or selectivity score; it is a descriptor column. The ENZ_PROP substrate_pred column follows the "substrate-pred" naming but does NOT measure kcat/Km for NADPH vs NADH.
- Structure prediction for each final candidate is NOT performed. Candidate structures were kept as parent-template with no new folding evidence. Structural-evolution evidence for the loop would require a folding model or focused remodeling tool (RFD/LigandMPNN/etc.), which was not deployed in this run.
- tmol_score is a whole-chain energy; it is not a cofactor-binding-energy or specificity metric. The 2'-phosphate loop is inspected in the frozen 1K8C structure visually; quantitative 2'-phosphate-loop geometry is NOT reported numerically.

### Jobs & usage
- tmol_agent: 1 accepted, 1 completed (score mode). 1 min billing.
- enz_prop_agent: parent job completed (3 units), round-1 job (4 units), round-2 job (2 units). 4 total scientific submission attempts; 3 ENZ_PROP jobs + 1 tmol job.
- No failed submissions, no partial failures, no unresolved uploads. No recovery attempts needed or made.
- Cumulative job-time billing ≈ 10 units; task-level LLM token usage not available from connector.

### Honest gap list (must be visible in final report)
1. Tool-based generation (inverse folding / saturation library) NOT executed; constrained mutation matrix by hand is a partial substitute.
2. Catalytic specificity (NADPH vs NADH) is NOT measured numerically. No catalog tool returns an NAD(P)H-selectivity index.
3. Structure evidence for final candidates is not re-folded; only the parent chain-A structure is scored.
4. 2'-phosphate loop geometry is qualitatively inspected (NAP ligand present in 1K8C), not quantitatively scored.
5. No Boltzmann inverse-folding (HyInv) run was performed; no RFD/LigandMPNN complex remodeling was executed.

These gaps are preserved, not papered over.

### What would resolve the gaps
(a) Run RFD3 or LigandMPNN/HyInv to generate loop sequences, or select a constrained mutation-search tool; (b) run a docking/binding-energy or specificity-index tool (none currently deployed); (c) predict structures of top-5 final candidates; (d) re-run ENZ_PROP end-to-end on final structural ensembles.

### Artifacts
- RUN_PLAN.json (frozen plan + hashes)
- candidates.csv / candidates.fasta (13 unique sequences)
- observations.csv (13 rows, parent + 12 variants)
- selection.csv (5 rows, rank 1..5)
- selection_seal.json (sha256 of selection.csv)
- jobs.json / usage.json
- provenance.json (SHA-256 of all artifacts and inputs)
- tmp/chainA.pdb (chain-A extract used for tmol score)
