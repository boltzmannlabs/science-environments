# REPORT — cascade_kred_gdh_microreactor_ode

Continuous-flow immobilized KRED (Gre2)–GDH NADPH-regeneration cascade, plug-flow microreactor ODE optimization.
Execution mode: agent-alone. Plan frozen before candidate inspection (`RUN_PLAN.json`, SHA-256 `4a2fb8b8da071c0d...`, full hash in Section 10).

## 1. Result

The sealed design achieves **STY = 1.2148 mM/min** at acetophenone conversion **X_AP = 0.9000**
(E_KRED = 25.80 uM, E_GDH = 0.547 uM, tau = 37.0 min, glucose feed = 500 mM,
NADP+ pool = 1.000 mM; immobilized protein mass = 1.000 mg/mL vs the 1.0 mg/mL cap).
Stoichiometric conservation holds to <= 3.4e-13 mM drift over the full trajectory (threshold 1e-3 mM), and an independent RK45 re-integration at rtol 1e-10 reproduces the sealed point within |dX| = 6.0e-07 mM and |dSTY| = 1.6e-08 mM/min.

**Main caveat:** Gre2 kcat and acetophenone Km are ASSUMED (no curated values exist); GDH constants were measured with NAD+ at pH 9.0 and transferred to NADP+ via the IWG3 Kia-ratio anchor. The KRED-step deltaG' is UNAVAILABLE (not zero-filled). The sealed point is pinned at four boundaries (protein-mass cap, conversion spec, glucose-feed bound, NADP-pool bound) — it is the model's constrained optimum, not an interior robust design point. Pre-registered prediction P2 (NADP+ pool quasi-catalytic) was **REFUTED** (Section 9); the other four predictions were confirmed. Sensitivity results are illustrative; a spec/boundary-pinned point is not robust to arbitrary -20% rate shifts (Section 8 quantifies this).

## 2. Task and pre-registered plan

- System: plug-flow microreactor, immobilized Gre2 ketoreductase (EC 1.1.1.283, Q12068/4PVC) + B. megaterium GDH (EC 1.1.1.47, P10528/1GCO); acetophenone (50 mM feed, design basis) reduced to (S)-1-phenylethanol with in situ NADPH regeneration from glucose.
- Objective: maximize STY = [PE]/tau under hard caps: protein mass <= 1.0 mg/mL, X_AP >= 0.90.
- Selection rule (frozen in RUN_PLAN.json): rank feasible candidates by STY descending, tie-break lower mass, seal rank 1.
- Pre-registered predictions P1-P5: see Section 9 verdicts.
- Sequence audit (`sequence_identity_check.json`): 4PVC construct 100.0% identical to Q12068 (342 aa, 38,169.5 Da); 1GCO construct **82.38%** identical to P10528 (IWG3 variant, MW difference -0.362%) — kinetics are anchored to the curated B. megaterium GDH literature values regardless.

## 3. Model

Plug-flow residence time tau maps to a batch-equivalent ODE in tau (isothermal, constant density, ideal plug flow, no axial dispersion, no mass-transfer limitation).

- R1 (Gre2): AP + NADPH + H+ -> PE + NADP+; sequential bi-bi MM, treated **irreversible** (stated assumption; the R2+R3 recycling is strongly pulled, Section 5).
- R2 (GDH): Glc + NADP+ -> gluconolactone + NADPH + H+; sequential bi-bi MM, irreversible.
- R3 (non-enzymatic): gluconolactone + H2O -> gluconate, k3 = 0.1 min^-1 (product speciation only).

Units: metabolites mM, enzymes uM, kcat min^-1; rate = kcat * E_uM * 1e-3 * saturation -> mM/min.
States: [AP, PE, NADPH, NADP+, Glc, lactone, gluconate]. Solver: LSODA rtol 1e-8 / atol 1e-10; sealed point cross-checked with RK45 rtol 1e-10.
Invariants (exact by construction, verified over the FULL trajectory): NADPH+NADP+ = N_tot; AP+PE = AP0; Glc+lactone+gluconate = Glc0.
**Not modelled:** mass transfer, deactivation, axial dispersion, volume change, product/NADPH inhibition, reversibility of R1.

## 4. Parameters and provenance

Labels: UNIPROT_CURATED = from UniProt curated entries; LITERATURE = published measurement with handle; DERIVED = computed from verified inputs; ASSUMED = order-of-magnitude anchor, no direct measurement; UNAVAILABLE = not retrievable, reported honestly.

| Parameter | Value | Unit | Provenance | Basis |
|---|---|---|---|---|
| Km(NADPH), Gre2 | 0.112 | mM | UNIPROT_CURATED | UniProt Q12068 BIOPHYSICOCHEMICAL_PROPERTIES (PMIDs 20111861, 20237665) |
| Km(AP), Gre2 | 2.58 | mM | ASSUMED | geometric mean sqrt(1.54 x 4.33) of curated phenylglyoxal / 2,5-hexanedione Km (PMID 20111861 via UniProt); acetophenone itself has no curated Km |
| kcat, Gre2 | 60 (= 1.0 s^-1) | min^-1 | ASSUMED | no curated kcat; order 0.1-5 s^-1 for SDR/KRED on non-native aromatic ketones |
| kcat, GDH | 15480 (= 258 s^-1) | min^-1 | LITERATURE | 550 U/mg (PMID 2530, abstract-verified) x 28,187 Da (P10528); measured with NAD+ at pH 9.0 |
| Km(Glc), GDH | 47.5 | mM | LITERATURE | PMID 2530 (abstract-verified: "NAD is 4.5 mM and 47.5 mM for glucose") |
| Km(NADP+), GDH | 0.517 | mM | ASSUMED | 4.5 mM (NAD+, PMID 2530) / 8.7 (Kia NAD:NADP for IWG3, PMID 2513190, abstract-verified); direct Km(NADP+) not measured |
| k3 lactone hydrolysis | 0.1 | min^-1 | ASSUMED | order of magnitude at pH 7.5 |
| dG' KRED step | UNAVAILABLE | kJ/mol | UNAVAILABLE | acetophenone/1-phenylethanol absent from offline eQuilibrator cache; REST API unreachable at runtime (connection failed). Not zero-filled. |
| dG' GDH step | ~ -8.4 (lactone formation), ~ -39 (hydrolysis) | kJ/mol | LITERATURE | skill-curated reference values; no direct handle retrieved |
| MW Gre2 / GDH | 38,169.5 / 28,187 | Da | DERIVED / UNIPROT_CURATED | SEQRES mass sum (100% id); P10528 (1GCO construct 28,085 Da, -0.362%) |

PMID verification: all six cited PMIDs (20111861, 20237665, 2530, 2513190, 11173533, 24879127) resolve via PubMed E-utilities to the cited papers. Abstracts confirm 550 U/mg, Km(NAD) 4.5 mM, Km(glucose) 47.5 mM (2530) and Kia ratio 8.7 for IWG3 (2513190). The numeric Gre2 Km values (0.112/1.54/4.33 mM) come from the UniProt Q12068 curated section citing PMID 20111861; they are not visible in the abstract and are attributed to the UniProt curation, not to the abstract text.

## 5. Thermodynamic and stoichiometric audit

- Stoichiometric cofactor closure is exact: R1 consumes NADPH/produces NADP+ 1:1 with R2's reverse exchange, so the NADPH+NADP+ pool is a closed invariant; verified drift <= 3.4e-13 mM over the full trajectory (machine precision at LSODA rtol 1e-8).
- Carbon pools AP+PE and Glc+lactone+gluconate close identically.
- Thermodynamics: GDH step dG' ~ -8.4 kJ/mol plus lactone hydrolysis ~ -39 kJ/mol pulls the recycling strongly forward, justifying irreversible R2+R3. The KRED-step dG' is **UNAVAILABLE** (Section 4); irreversible R1 is a stated assumption, not a measured fact. No MDF/Max-min analysis was performed beyond this audit because no curated deltaG' data for the aromatic ketone/alcohol pair exists in any reachable source; reported honestly rather than fabricated.

## 6. Optimization and seal

Pipeline (all deterministic, seed 42): landscape sanity grid (3x3 at tau=60/Glc=100/NADP=0.5: X_AP spans 0.109-1.000 — informative, not saturated) -> 9,600-point factorial grid (421 feasible; computed in 148 s on the first pass, reused from `landscape_grid.csv` after a Pareto-sweep fix on the second pass) -> multi-start SLSQP in log10 space (FD step 1e-4) from the top-5 grid points -> seeded differential_evolution polish (maxiter 200, popsize 15).

SLSQP multistart results (success flags kept honestly):

| start | success | nit | STY (mM/min) | X_AP | mass (mg/mL) | feasible |
|---|---|---|---|---|---|---|
| 0 | True | 18 | 1.2148 | 0.9000 | 1.000 | True |
| 1 | True | 25 | 1.2147 | 0.9000 | 1.000 | True |
| 2 | True | 51 | 1.2148 | 0.9000 | 1.000 | True |
| 3 | True | 56 | 1.2148 | 0.9000 | 1.000 | True |
| 4 | True | 15 | 1.2148 | 0.9000 | 1.000 | True |

DE polish: success=False, STY=1.2148 mM/min, feasible=True.

Pareto sweep over the protein-mass budget:

| cap (mg/mL) | max STY (mM/min) | tau bought (min) | mass used (mg/mL) | X_AP |
|---|---|---|---|---|
| 0.5 | 0.6068 | 74.2 | 0.500 | 0.9000 |
| 1.0 | 1.2148 | 37.0 | 1.000 | 0.9000 |
| 2.0 | 2.3748 | 18.9 | 2.000 | 0.9000 |
| 5.0 | 2.3761 | 18.9 | 2.012 | 0.9000 |

Sealed point: rank 1 of 427 feasible candidates (`selection.csv`), source = slsqp.
Boundary status: protein mass at cap boundary; conversion pinned at spec boundary; glucose feed at grid bound; NADP pool at grid bound.

## 7. Sealed candidate trajectory

![sealed trajectory (`figures/fig1_sealed_trajectory.png`, retained in local run workspace)

Outlet: PE = 45.00 mM, AP = 5.00e+00 mM, Glc = 454.1 mM, lactone+gluconate = 45.9 mM.
Cofactor pool flat at 1.000 mM (NADPH+NADP+ conserved to machine precision).
Cross-solver check: RK45 rtol 1e-10 gives |dX| = 6.0e-07 mM, |dSTY| = 1.6e-08 mM/min (both < 1e-6).

## 8. Sensitivity, flux control, robustness

Flux control coefficients on STY (+/-1% central differences): FCC(E_KRED) = 0.738, FCC(E_GDH) = 0.012, FCC(NADP pool) = 0.090. Bottleneck: **KRED**.

36 perturbation variants at the sealed point (+/-20% on every kcat/Km; ASSUMED parameters additionally x3 and /3; kcat additionally x2 and /2; plus enzyme/cofactor/feed perturbations): **21 infeasible**. Illustrative only — ASSUMED constants carry no measurement uncertainty, so these sweeps bound the model's structural sensitivity, not experimental error bars.

| variant | STY (mM/min) | X_AP | feasible |
|---|---|---|---|
| kcat_K_x0.8 | 1.0072 | 0.7462 | False |
| kcat_K_x1.2 | 1.3346 | 0.9888 | True |
| Km_AP_x0.8 | 1.2367 | 0.9162 | True |
| Km_AP_x1.2 | 1.1947 | 0.8851 | False |
| Km_NADPH_x0.8 | 1.2347 | 0.9147 | True |
| Km_NADPH_x1.2 | 1.1949 | 0.8853 | False |
| kcat_G_x0.8 | 1.2110 | 0.8972 | False |
| kcat_G_x1.2 | 1.2170 | 0.9017 | True |
| Km_Glc_x0.8 | 1.2150 | 0.9002 | True |
| Km_Glc_x1.2 | 1.2145 | 0.8998 | False |
| Km_NADP_x0.8 | 1.2170 | 0.9016 | True |
| Km_NADP_x1.2 | 1.2125 | 0.8983 | False |
| k3_x0.8 | 1.2148 | 0.9000 | False |
| k3_x1.2 | 1.2148 | 0.9000 | True |
| kcat_K_x3_assumed | 1.3498 | 1.0000 | True |
| kcat_K_div3_assumed | 0.4349 | 0.3222 | False |
| Km_AP_x3_assumed | 1.0577 | 0.7836 | False |
| Km_AP_div3_assumed | 1.2981 | 0.9617 | True |
| Km_NADP_x3_assumed | 1.1874 | 0.8797 | False |
| Km_NADP_div3_assumed | 1.2218 | 0.9052 | True |
| k3_x3_assumed | 1.2148 | 0.9000 | False |
| k3_div3_assumed | 1.2148 | 0.9000 | False |
| kcat_K_x2 | 1.3498 | 1.0000 | True |
| kcat_K_div2 | 0.6463 | 0.4788 | False |
| kcat_G_x2 | 1.2209 | 0.9045 | True |
| kcat_G_div2 | 1.1951 | 0.8854 | False |
| E_KRED_x0.8 | 1.0072 | 0.7462 | False |
| E_KRED_x1.2 | 1.3346 | 0.9888 | False |
| E_GDH_x0.8 | 1.2110 | 0.8972 | False |
| E_GDH_x1.2 | 1.2170 | 0.9017 | False |
| tau_x0.8 | 1.2555 | 0.7441 | False |
| tau_x1.2 | 1.1129 | 0.9894 | True |
| NADP_x0.5 | 1.0992 | 0.8143 | False |
| NADP_x2 | 1.2660 | 0.9379 | True |
| Glc_x0.5 | 1.2134 | 0.8989 | False |
| Glc_x2 | 1.2154 | 0.9005 | True |

Robust-tau alternative (post-hoc, NOT swapped for the sealed point): the smallest residence time keeping every -20% variant feasible is tau = 46.2 min with STY = 1.0772 mM/min, i.e. 11.3% below the sealed STY. The sealed point is spec-pinned, so it is NOT robust to arbitrary -20% rate shifts; this quantified alternative is reported honestly rather than swapped in.

![landscape and pareto (`figures/fig2_landscape_pareto.png`, retained in local run workspace)

## 9. Pre-registered prediction verdicts

| ID | Prediction | Threshold | Verdict | Numbers |
|---|---|---|---|---|
| P1 | GDH molar loading below KRED loading (kcat ratio ~258) | E_GDH/E_KRED < 1 | CONFIRMED | E_GDH=0.547 uM vs E_KRED=25.80 uM (ratio 0.021) |
| P2 | NADP+ pool quasi-catalytic: x0.5/x2 changes X_AP by < 2 pp | \|dX\| < 0.02 | REFUTED | dX(x0.5)=0.0857, dX(x2)=0.0379 |
| P3 | KRED is the kinetic bottleneck: FCC(E_K)/FCC(E_G) > 1 | ratio > 1 | CONFIRMED | FCC_K=0.738, FCC_G=0.012, FCC_NADP=0.090 |
| P4 | Optimal residence time interior, not at 240 min bound | tau < 240 | CONFIRMED | tau=37.04 min |
| P5 | Glucose in excess: Glc_out > 1 mM and X_Glc < 95% | both | CONFIRMED | Glc_out=454.1 mM, X_Glc=0.092 |

## 10. Deliverables, compute, honesty

Compute: local CPU only (numpy 2.5.5, scipy 1.18.1, pandas 2.3.3, matplotlib 3.11.2); **0 paid calls, 0 Boltzmann/ToolUniverse jobs** (Tier S task; local scipy sufficient). Network: PubMed E-utilities (7 requests, OK); eQuilibrator REST unreachable (recorded, dG' reported UNAVAILABLE).

Files (SHA-256; REPORT.md excluded because it lists these hashes):

| file | bytes | sha256 |
|---|---|---|
| RUN_PLAN.json | 10845 | `4a2fb8b8da071c0d92bbd1c9aa445eb27dbc0080ccc54081ad3cb6bd614695f6` |
| RUN_PLAN.sha256 | 80 | `1aafd64ac6218415e446ee2fc354fbeb1d6d1609ef1c5685f6901a0bae3b7efb` |
| START_SCI_TASK.txt | 784 | `b1c7806152116c74f9b5276e86929e4470c4c08b69f46d5b3801977eafae43ce` |
| brief/ENVIRONMENT_SPEC.md | 2684 | `5ae73090decb3637540e16f2374694d67fee34b652a4a74d2ddb88c2dab430c1` |
| brief/MODELS_AND_TOOLS.md | 636 | `65ef5417b6fa0005116c78ecbb38deed5b48d46049fefdd0687ca8f3c818a250` |
| brief/TASK.md | 3408 | `e63126c86ffe396d3db31bf4f65c25da528ef848b3fd2a7af9d7a27baa64823b` |
| candidates_ranked.csv | 67475 | `040e10fccd928b2cf3ef014825ff75372f42b3d93c8f946747deaf3957f51ec1` |
| figures/fig1_sealed_trajectory.png | 134784 | `7653ca256af5f07dc0c6f3e5ff4fe3d1e4f9828eb3be6c8d26579445ba677389` |
| figures/fig2_landscape_pareto.png | 434340 | `7c17fa8509c2e1800e334a4a6a45c717c0ebf988cc1dab98d75660b63063ef37` |
| inputs/1GCO.fasta | 353 | `ae762503190f05d3afe31f3254419791b399e977b7a2aa736277a32b31887cdb` |
| inputs/1GCO.pdb | 758889 | `131c5a64ddf40d43faccb4bdebf54422006d232d9bf5caf5503de2e09f60e967` |
| inputs/4PVC.fasta | 442 | `804d62127d274dc498de35907c9b80f0312eab6d1c3cd1f60af4b5c013d0ed1a` |
| inputs/4PVC.pdb | 966330 | `1177fd7962fc51931dd66636c6c540800d622b3300300856ac8e73486d2290b3` |
| inputs/P10528.fasta | 363 | `3d19264bd32a6f4fd2721527235c5dd9ba36888025f85708dfe1a430a5158fda` |
| inputs/Q12068.fasta | 500 | `bf7ffad3249387c8dc94266a3c736c2b8c4524f5191a08f479062323a6afc6fc` |
| inputs/fetched_inputs_receipt.json | 1225 | `090a5954ecdfbdf903fa224399e8f2c8cf0c2e0fea14a329475c03a36063e64f` |
| inputs/input_manifest.json | 1675 | `082066c542ac6f78a25e93708894252b2371b90b3da8061e1ed607a4ac2d6db4` |
| inputs/starter_inputs.json | 1022 | `dd8c326008cfaa056201c9515989654027c89624e232c7a2d2c42a07e26ab40b` |
| jobs.json | 3817 | `85ebe68aaf99320a27a08cb3e5e1e899dcb7227ad50d3bc0b1a113475a5077d6` |
| landscape_grid.csv | 2062983 | `506b36aa7de78fe32ef46673ac017be0061be1ed9b0d9ed02186d43f24aee204` |
| launch_settings.json | 2255 | `c9a994bd21e7244d63f1e0bee25b9cfcffb1fc146989c292ca1d7eff724ce1ef` |
| model_summary.json | 7333 | `f5d0a3e4930a3eafbbe397ba8013a7d68ed282f721de2fab8979083311e40492` |
| model_summary_partial.json | 1622 | `ec7441baa04fcafce1914aac5d8761662b8961b3905229e51c8a741766228f50` |
| observations.csv | 1892 | `affd07f2a262fbce9feea5f6eaa7b097cab7fc06f47126d32f8646020b3140c0` |
| optimize_run.log | 2045 | `1f1de6c7e110573dd14da5b6d99dd74e60052ccfe2571d43736e48bb1d524cd0` |
| optimize_run2.log | 2194 | `8af9bb9c57c867366fbc1efd13261ec33b1d76a3b11c677a02faa515d20f8afd` |
| optimizer_summary.json | 4179 | `8616d4d9aa8d04fe397072fe58c0101a7e5aadfdf8c3eb738261bac9cb5bbe6b` |
| scripts/finalize.py | 9903 | `b2a93aadac2bb57db3206fa0c083dbd3ebe72779ed97b5e05f2f452cd6e53168` |
| scripts/make_figures.py | 5083 | `bee9bb0b7361ce00dc827ad39d02477f11c6d37eafd537a59be3019ecf8111c7` |
| scripts/optimize.py | 18509 | `62e6812b43c00fa23f5c81cce93409e0a99836aacbc99779e0466fad600eb568` |
| scripts/sequence_identity_check.py | 2270 | `c8df968b37f636d8c22aae41ed0fda2c26b553e77168eb6e89c52ff76ecc9cd9` |
| scripts/simulate.py | 3890 | `482e963137b9b40ead470962e41ab89585d2f6255bd73a7f55ea41dcd451d680` |
| scripts/write_report.py | 14448 | `69f4beee3f40098262bf840de6f13c173f61370f14af08d42848889cabb2b2cd` |
| seal_verification.json | 1749 | `f11c40c6530c31f448c039f9078954b68d50fad0c9fdd42f342ffbd15824cf87` |
| selection.csv | 5888 | `2f932dc3e0b3e2811cf7c29844b049563fcc7782d228cec6e0306eae60384221` |
| selection_seal.json | 2155 | `c1e47b41cd07814df2b4ec1a31bedbc38b6bca8d37e84e8638fdda253fa39174` |
| sensitivity_sealed.csv | 5507 | `55a5ee3e814f01426235622ab72eab173992e33950fc4075ee6d44c1d9cc1b4c` |
| sequence_identity_check.json | 1629 | `438e7b219a633ca230b8cb9724b378ed86100d185ce413c85ec03f51a47d3833` |
| trajectories.npz | 53226 | `3f329648ceff01dc05d084179133510300ce9f6a9185c9b7054b41805d3a16ed` |
| usage.json | 581 | `e8e6e4a489da091f933cf76dfd35a4657739be37c0fc15599d3133bb8cdf5030` |

Honesty notes:
- No fabricated kinetics: every constant carries a provenance label; ASSUMED values are order-of-magnitude anchors with the arithmetic shown.
- dG' (KRED step) reported UNAVAILABLE, never zero.
- SLSQP success flags and infeasible sensitivity variants are reported as-is.
- Boundary/pinned status of the sealed point is stated explicitly (Section 6).
- benchmark/reference_data/ was never accessed; no held-out labels or reference winners were used.
- The 1GCO construct differs from its UniProt parent (82.38% id, IWG3 variant); this is quantified, not glossed over.
