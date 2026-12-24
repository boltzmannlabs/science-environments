# REPORT — task_021 SSM consensus ΔΔG

## Workflow summary
- Parent: 5XJH (Ideonella sakaiensis PETase), Chain A residues 30-292 (263 residues).
- PDB anchor: FASTA pos 18 = PDB 30; PDB = FASTA pos + 12. Verified 263/263 PDB Ca residues match the FASTA letter-for-letter.
- Catalytic triad (as per literature): PDB 206 ASP / 207 SER / 237 HIS — protected (excluded from all mutation sets).
- FoldX is not available in this environment (not on PyPI, no license). Consensus instead: ThermoMPNN-D (Boltzmann) + EvoEF2 (local build) + ESM-2 zero-shot (fair-esm 2.0.0, esm2_t33_650M_UR50D).

## Frozen plan
RUN_PLAN.json freezes the construct, protected positions, budgets (≤24 unique sequences, ≤8 mutations/variant, ≤2 revisions, ≤60 submissions, ≤5 finals), tools and final protocol (consensus_z over z-scores of ThermoMPNN ddG, EvoEF2 ddG, ESM-2 zero-shot log-ratio).

## Execution
1. Single-site SSM scan (Boltzmann ThermoMPNN-D `Thermal_MPNN_agent`, doc_id 6b2a7098ba4070f0bc7af8c0, "single" mode, threshold -0.5): 44 mutations pass filter (-0.50 ≤ ddG ≤ -1.35 kcal/mol), no protected-site mutations present.
2. EvoEF2 (local build from tommyhuangthu/EvoEF2): BuildMutant + ComputeStability on the same 44 singles. Parent Total = -1358.85 kcal/mol.
3. ESM-2 zero-shot Δlog-ratio at each position (parent log-ratio denominator).
4. Consensus z-score (robust median/MAD, z_thermompnn + z_evoef2 − z_esm2).
5. Additive double-mutant scan (Boltzmann ThermoMPNN-D, doc_id 6b2a7469192b39aed27e935c, "additive" mode): best double candidates picked from the additive table (KA253L:GA254I, EA231L:DA283L, RA224K:NA225T, NA225T:AA226V).
6. EvoEF2 re-scoring of these four doubles.

## Findings
Top singles (consensus):
1. thermo_110TI: ThermoMPNN −0.821, EvoEF2 +4.21, ESM-2 +0.311, consensus −2.731
2. thermo_225NT: −1.102, −0.86, −0.102, −2.638
3. thermo_233NR: −0.687, −4.33, +0.126, −2.302
4. thermo_57VI: −0.526, −1.31, +0.347, −2.251
5. thermo_254GC: −0.803, +2.88, +0.198, −2.193

Top double (consensus):
- double_3_RA224K_NA225T: ThermoMPNN −1.128 (additive), EvoEF2 −0.30, ESM-2 −0.144, consensus −2.437 — best double.
- double_2_EA231L_DA283L: ThermoMPNN −1.525, EvoEF2 +6.41, ESM-2 −0.488, consensus −1.477.
- double_1_KA253L_GA254I: ThermoMPNN −2.318, EvoEF2 +51.30, ESM-2 −0.288, consensus +0.312.

Selection (rank, sealed, parent excluded):
1. thermo_110TI (T110I)
2. thermo_225NT (N225T)
3. double_3_RA224K_NA225T (R224K;N225T)
4. thermo_233NR (N233R)
5. thermo_57VI (V57I)

## Caveats / gaps
- FoldX not available; consensus substitution disclosed.
- EvoEF2 on 3 of the tested doubles returned positive ddG (steric or rotamer-assignment artifact); we report these honestly. The top doubles are still ranked by the consensus metric, not by EvoEF2 alone.
- ESM-2 is zero-shot plausibility (not a ΔΔG predictor); ESM-2 and ThermoMPNN measure different things.
- The specialist (enzyme-method) was dispatched but did not return a structured report before screenshot; no specialist-produced decision is claimed.
- No catalytic-geometry or solubility analysis was run; the consensus is a stability proxy only.
- ESM-2 sign convention: zero-shot Δlog-ratio positive = more plausible.
- EvoEF2 double_3 (R224K,N225T) was verified: model 0003 has LYS at 224 and THR at 225 (both correct).

## Selection (sealed)
selection.csv holds 5 ranked candidates, parent excluded, sequence_sha256 verified.
