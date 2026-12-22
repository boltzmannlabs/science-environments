# Stage 4 — Final Results — Top-10 Repurposing Shortlist for BCL-2/BCL-xL

## Venetoclax positive control
- Score (local Vina, 6O0K): **-11.55 kcal/mol** — canonical reference.
- All other scores relative to this calibration.

## Top-10 shortlist (rank = f(selectivity, BCL-2 score, CNS/ADMET, diversity))
1. CLIDINIUM — antispasmodic; BCL-2 -7.50, BCL-xL -0.32, delta -7.19; MW 352 PSA 46.5 clogP 2.70
2. ULIPRISTAL — emergency contraception; BCL-2 -9.63, BCL-xL -6.91, delta -2.72; MW 433 PSA 57.6 clogP 4.97
3. PROGESTERONE — HRT/contraception; BCL-2 -8.81, BCL-xL -6.12, delta -2.69; MW 314 PSA 34.1 clogP 4.72
4. PERFLEXANE — anesthetic adjuvant; BCL-2 -8.18, BCL-xL -5.88, delta -2.29; MW 338 PSA 0.0 clogP 4.65
5. SPARTEINE — cardiac-glycoside class; BCL-2 -7.90, BCL-xL -5.62, delta -2.28; MW 234 PSA 6.5 clogP 2.35
6. BREXPIPRAZOLE — 5-HT antagonist; BCL-2 -8.28, BCL-xL -6.13, delta -2.15; MW 433 PSA 48.6 clogP 4.72
7. BREXANOLONE — atypical anticonvulsant; BCL-2 -8.47, BCL-xL -6.34, delta -2.13; MW 318 PSA 37.3 clogP 4.60
8. ROSIGLITAZONE — T2D; BCL-2 -7.84, BCL-xL -5.92, delta -1.93; MW 357 PSA 71.5 clogP 2.49
9. CYPROHEPTADINE — antihistamine; BCL-2 -8.95, BCL-xL -7.04, delta -1.91; MW 287 PSA 3.2 clogP 4.70
10. AXITINIB — oncology TKI; BCL-2 -8.80, BCL-xL -7.05, delta -1.76; MW 386 PSA 70.7 clogP 4.64

## Caveats
- CLIDINIUM rank 1 is driven by a large selectivity delta against BCL-xL (-7.19); its absolute BCL-2 score (-7.50) is moderate — treat as a selectivity-priority candidate, not a strong binder.
- PERFLEXANE PSA ~0 suggests minimal CNS penetration due to lipophilicity/lack of polar contact — the docking pose is the strongest, but the drug is not a CNS candidate.
- Docking scores are estimates; none constitute measured affinity. Platelet selectivity against BCL-xL is inferred, not experimentally verified.
- Toxicological and clinical-use data are not exhaustive; candidates need preclinical confirmation before repurposing.
- Diversity: 1 CNS/hormonal anchor (ULIPRISTAL/PROGESTERONE), CNS-penetrant small-molecule (CLIDINIUM/SPARTEINE), known oncology TKI (AXITINIB), respiratory/antihistamine (CYPROHEPTADINE).

## Deliverables
- final_shortlist.csv (rank-ordered)
- poses/ (11 files: Top-10 + venetoclax control)
- ranked_pool.json, dock_results_raw.json, revisions.jsonl, manifest.json
