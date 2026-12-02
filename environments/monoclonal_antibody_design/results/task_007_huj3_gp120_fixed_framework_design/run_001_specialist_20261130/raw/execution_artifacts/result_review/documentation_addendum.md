# Documentation addendum — coefficient tables and tiebreak (closes review notes N1, N2)

Task: `task_007_huj3_gp120_fixed_framework_design`
Run: `run_001_huj3_cdr_fixed_framework_design`
Status: documentation-only. No numeric result, artifact hash, validated stage evidence, selection outcome or report conclusion changes; no scientific stage is re-executed.

## N1 — literal amino-acid coefficient tables (task requirement)

The task requires recording the amino-acid coefficient table, normalization and descriptor scale. The descriptor computations used the installed `peptides` 0.5.0 tables (executing env `/home/boltzmann10/anaconda3/envs/igdesign`). The tables below were extracted programmatically from that installation's `peptides.tables` module (not transcribed by hand) and are recorded here so the descriptor definitions are fully traceable.

PD1 (residue-volume-related signed PCA component; dimensionless, NOT Å³):
A −2.90, R +2.41, N −0.68, D −0.92, C −1.89, Q +0.36, E +0.16, G −4.04, H +0.83, I +0.51, L +0.52, K +0.92, M +0.92, F +2.22, P −1.25, S −2.36, T −1.19, W +4.28, Y +2.75, V −0.65.

PD2 (hydrophilicity-related signed PCA component; dimensionless, NOT Kyte–Doolittle):
A −1.03, R +1.31, N +0.79, D +1.23, C +0.15, Q +1.09, E +1.28, G +0.01, H +1.15, I −1.32, L −1.40, K +1.23, M −1.42, F −1.47, P −0.64, S +0.38, T +0.28, W −0.18, Y −0.18, V −1.27.

Normalization/aggregation: `physical_descriptors()` maps each segment residue via `profile(table, window=1)` and returns the arithmetic mean over the exact segment (sum of per-residue coefficients / segment length); no other normalization. Unknown residues would take coefficient 0.0 but still count in the denominator; all task segments are standard residues.

Charge (PD3) sign table (`CHARGE['sign']`): R +1, H +1, K +1, D −1, E −1, C −1, Y −1; all others 0. Lehninger pKa (`PK['Lehninger']`): C 8.18, D 3.65, E 4.25, H 6.00, K 10.53, R 12.48, Y 10.07, nTer 9.69, cTer 2.34. Per-residue Henderson–Hasselbalch term `sign / (1 + 10^(sign·(pH − pKa)))`; pH 7.4; terminal groups included (isolated-segment convention); units elementary charge (e). For the extracted segment as an isolated peptide the termini contribute ≈ +0.9998 (nTer) and ≈ −1.0000 (cTer).

## N2 — selection-rule tiebreak wording

The predeclared rule is: mean rank of ascending |ΔPD1|, |ΔPD2|, |ΔPD3| versus the fresh in-batch parent; take the five smallest; ties broken by fewer in-mask substitutions then generation order. The implemented final sort key in `compute_properties.py` adds the candidate's PD1 value as an additional deterministic tertiary key after the declared keys and before candidate ID. The independent reviewer recomputed the top-5 for every graph from the raw deltas and confirmed that all reported shortlisted candidates and average ranks are unchanged; only non-shortlisted G3 candidates reorder. This addendum records the implementation detail for full traceability; it does not alter any reported result.

## Closure statement

Both notes are documentation-only, have no effect on any measured value or selection outcome, and are closed by this addendum. The independent review verdict remains `accept_with_notes` with `unresolved_required = []`.
