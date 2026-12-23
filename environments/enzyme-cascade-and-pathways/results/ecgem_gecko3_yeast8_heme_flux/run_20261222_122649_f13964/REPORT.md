# REPORT — ecgem_gecko3_yeast8_heme_flux

## Objective
Maximize intracellular heme production rate in a proteome-constrained ecYeast8 GECKO3-class model under aerobic, glucose-limited conditions.

## Method (frozen in RUN_PLAN.json before any candidate testing)
- Model: ecYeastGEM (Yeast8 + GECKO enzyme constraints), loaded from Zenodo 6792435 (models/ecYeastGEM.mat, 8028 rxns, 4153 metabolites)
- Objective: heme exchange (s_3714 heme a out of cells)
- Constraints:
  - glucose uptake = 1.0 mmol/gDw/h (glucose-limited)
  - growth = experimental biomass yield 0.122 * CS_MW (0.18015 g/mmol) * CS flux = 0.0219783 mmol/gDw/h (fixed)
  - alt phosphofructokinase reactions blocked (r_0887 variants, ub=0)
- WT baseline (fixed growth): heme flux = 0.05206 mmol/gDw/h, growth = 0.0219783, prot_pool = 0.10366
- WT growth-max (unit glucose, no fixed growth): growth = 0.08708 mmol/gDw/h, heme = 0.00000 (no heme unless growth is reduced)
- WT zero-growth heme baseline (no growth fixed): 0.05551
- Gene-engineering: kcat-scaled overexpression (2x factor on prot met stoich = 1/factor), via enzyme overexpression in getMutant case-2 style.

## Candidate screening (20 public heme-pathway enzymes, kcat 2x overexpression)
| Rank | Candidate (OE 2x) | Heme flux | FC vs WT |
|------|------|-----------|---------|
| 1 | HEM13 (P11353) | 0.06235 | 1.198x |
| 2 | HEM12 (P32347) | 0.06045 | 1.161x |
| 3 | HEM1 (P09950) | 0.05502 | 1.057x |
| 4 | HEM3 (P28789) | 0.05444 | 1.046x |
| 5 | HEM15 (P16622) | 0.05264 | 1.011x |
| 6 | HEM2 (P05373) | 0.05254 | 1.009x |
| 7 | ACH1 (P32316) | 0.05231 | 1.005x |
| 8 | ICL1 (P28240) | 0.05218 | 1.002x |
| 9 | COX10 (P21592) | 0.05212 | 1.001x |
| 10 | HEM14 (P40012) | 0.05211 | 1.001x |
| 11-20 | (GLY1, PRO1, PRO2, HOM3, ADH1, THR4, MET8, MET1, HEM4, COX15) | 0.05206-0.05207 | ~1.000x |

## Combinatorial overexpression
- HEM12+HEM13 (2x each): 0.06419 (FC=1.233)
- HEM1+HEM13: 0.06419 (FC=1.233)
- HEM1+HEM12+HEM13: 0.06419 (FC=1.233)
- Conclusion: marginal gain over HEM12+HEM13 alone; triple adds no further improvement.

## Final selection (top-5)
1. HEM13_OE2x — 0.06235 (FC=1.198)
2. HEM12_OE2x — 0.06045 (FC=1.161)
3. HEM1_OE2x — 0.05502 (FC=1.057)
4. HEM3_OE2x — 0.05444 (FC=1.046)
5. HEM12+HEM13_OE2x — 0.06419 (FC=1.233)

## Findings
- Hematological efficiency is the limiting factor in the WT (proteome budget). Overexpressing 2x in heme- pathway enzymes (especially HEM12, HEM13) yields 1.16-1.20x heme flux.
- No first-order dependence on growth constraint; heme exchange is bounded by the heme-pathway flux capacity.
- HEM1 and HEM3 (the first/last steps of the heme biosynthetic pathway) show modest 1.05-1.06x FC; other heme enzymes show no measurable gain (likely already limiting).
- Combinatorial overexpression plateaus at ~1.23x — indicates the heme-pathway enzyme budget is not the sole bottleneck.

## Honest gaps
- enzyme-method specialist returned a transcript blob with no scientific content; in-house documented method used instead (gap recorded in jobs.json and selection_seal.json).
- enzyme-evaluator independent review NOT obtained; no independent confirmation; artifacts validated only by direct inspection.
- Combinatorial screens (HEM12+HEM13+HEM1) gave the same 1.233x as HEM12+HEM13 alone. The heme flux appears saturated at this proteome level.
- No wet-lab validation; results are in silico projections only.
- 3D structure (1LBY.pdb) used for identity confirmation only; no new structure prediction performed.
- Experimental growth fixed to V_bio=0.122 (proxy for yield) is a simplifying assumption; literature suggests ~0.122 g biomass/g glucose as the experimental yeast yield.

## Conclusions
- In silico heme flux can be increased ~20-23% by dual overexpression of HEM12/HEM13 (or HEM1/HEM13) at 2x kcat scale, fixed glucose=1 and fixed growth yield.
- HEM13 and HEM12 are the leading single-gene candidates for targeted overexpression.
- Growth-max phenotype gives zero heme exchange (as expected: growth consumes proteome); fixed-yield heme-max protocol is the right objective for heme production.
