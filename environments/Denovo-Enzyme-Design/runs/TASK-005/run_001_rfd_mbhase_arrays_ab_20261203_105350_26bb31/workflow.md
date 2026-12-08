# Workflow — run_001_rfd_mbhase_arrays_ab_20261203_105350_26bb31

Task: `TASK-005` ([Morita–Baylis–Hillman catalytic-array design](../../../tasks/TASK-005-riff-diff-mbhases/task.md))  
SCI Session: `20261203_105350_26bb31` (`denovo_5`)

## Objective and inputs

Separately scaffold two MBHase catalytic arrays — **Array A** (BH32.14-derived: `His A2`, `Trp A3`, `Arg A4`, `Glu A6`; `CHO Z1` + `NBA Z2`) and **Array B** (BH1.8-derived: `His A23`, `Glu A26`, `Glu B6`, `Trp E3`; `MIH Z1`) — design/refine sequences, predict independent folds, and compute cohort-specific confidence, catalytic-sidechain RMSD, SAP/residue, structural energy/residue, plus Array-B `Glu A26` pKa and product displacement RMSD.

## Performed steps

| Stage | Cohort | Purpose | Status |
| --- | --- | --- | --- |
| S0_prep_and_audit | Array A & Array B (separate) | Validate starting arrays, chemistry (`CHO+NBA` vs `MIH`), residue maps, and Array-B common-heavy-atom product map; pass independent readiness review (`A_readiness: accepted_current_runtime_v4`) | Completed |
| S1_scaffold_B | Array B (BH1.8) | Native 50-step RFdiffusion (`Base_ckpt`, seed 42) → `denovo_5_B_42.pdb` + `.trb` | Completed (`unreviewed`) |
| S1_scaffold_A | Array A (BH32.14) | Native 50-step RFdiffusion (`Base_ckpt`, seed 42, `479.2 s`) → `denovo_5_A_42.pdb` + `.trb` | Completed (`unreviewed`) |
| S2_sequence_design | Array A & B | LigandMPNN / iterative refinement | Not started |
| S3_fold_and_repack | Array A & B | Independent folding + AttnPacker repacking + catalytic RMSD / SAP / energy | Not started |
| S4_array_B_chemistry | Array B only | PROPKA `Glu A26` pKa + common-atom product displacement RMSD | Not started |

## Configuration and results

- [Run configuration](../../../config/tasks/TASK-005/run_001_rfd_mbhase_arrays_ab_20261203_105350_26bb31.json)
- [Run metadata](run.json)
- [Input manifest](input_manifest.json)
- [Result report](../../../results/TASK-005/run_001_rfd_mbhase_arrays_ab_20261203_105350_26bb31/REPORT.md)
- [Result provenance](../../../results/TASK-005/run_001_rfd_mbhase_arrays_ab_20261203_105350_26bb31/provenance.json)
- [Run evaluation](../../../results/TASK-005/run_001_rfd_mbhase_arrays_ab_20261203_105350_26bb31/evaluation.json)
