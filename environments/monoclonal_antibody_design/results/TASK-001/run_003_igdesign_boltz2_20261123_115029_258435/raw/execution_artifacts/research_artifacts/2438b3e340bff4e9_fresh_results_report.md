# task_001 HER2/trastuzumab interaction optimization - fresh campaign results
Run: fresh_mab_campaign_20261120T071458Z / run_001_platform; date 2026-11-20/21.

## Matched evaluation protocol (frozen v3)
All 16 candidates + reference predicted de novo by Boltz2 (entities VH+VL+HER2-607);
each job returned 2 pairwise records (VH-VL, VH-HER2); Prodigy dG computed on the
matched VH-HER2 record (chains A,B) for reference AND candidates identically.
Reference trastuzumab VH-HER2: dG = -10.4 kcal/mol (Prodigy on Boltz2 structure).

## Prodigy final ranking (dG kcal/mol, more negative = stronger predicted binding)
1. T001-A-001 -11.5 (ddG -1.1, 3H+5L mutations)   <- best
2. T001-A-008 -11.4 (ddG -1.0, 2H+5L)
3. T001-A-006 -11.0 (ddG -0.6, 2H+5L)
4. T001-B-006 -10.9 (ddG -0.5, 4H+3L)
5. T001-B-007 -10.9 (ddG -0.5, 5H+3L)
6. T001-A-007 -10.8 (ddG -0.4, 3H+5L)
7. T001-B-002 -10.6 (ddG -0.2, 6H+2L)
8. T001-B-003 -10.4 (ddG  0.0, 6H+3L)
... 16. T001-B-001 -8.2 (ddG +2.2)
7/16 candidates beat the reference under the matched protocol; all arm-A AntiBMPNN
top-3 and 4/8 of arm A improve; igdesign arm B improves in 4/8.

## Boltz2 interface confidence (VH-HER2 iptm)
Top: T001-A-001 0.672, T001-B-007 0.585, T001-A-006 0.522, T001-A-003 0.480.
Reference iptm 0.183 is the lowest of all 17 runs - de novo Boltz2 places the
reference Fv interface less confidently than the designed candidates, so absolute
dG values carry protocol-dependent uncertainty; rankings are within-protocol only.

## Benchmark comparison vs published values (reference.md/comparison.md)
Published benchmark reports Rosetta-style REU/ddG outcomes for trastuzumab-HER2
interface mutations; those values are NOT directly comparable to Prodigy dG on
Boltz2 de novo structures (different energy functions and structures). Per task
rules, published REU values never enter new-result fields; they are reported
side-by-side only. Within our matched protocol the best design (A-001) achieves
Prodigy ddG -1.1 kcal/mol vs reference with 8 mutations (3H, 5L), all inside the
declared editable set (B:50,52,57-59,99,103-105; A:28-32,91-94), disulfides intact.

## Honest gaps
- Secondary evaluators (Mol_Probity, tm_align, ipSAE, Antibody_Prediction,
  Thermal_MPNN) NOT yet run - this is the Prodigy-primary comparison only.
- StaB-ddG (arm C) reported as raw values; RT-S11 sign convention unresolved.
- Boltz2 never produced VL-HER2 records; VL-mediated effects on HER2 binding are
  not measured by this protocol.
- DEF-001 (numbering enum) and DEF-002 (corrupted-payload Boltz2 job, quarantined)
  remain recorded; corrected A-001 resubmission used for all results here.
- No experimental (SPR/BLI) validation exists for any candidate.
