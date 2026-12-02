import json, hashlib
NEW='/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task4_subagent/task_004_lcat_reference_fab_cdrh3_reconstruction/alternatives_without_epitope_abgen_20261124'
metrics=json.load(open(NEW+'/runs/s5_eval/metrics_summary.json'))
report=f"""# LCAT / 5BV7 CDR-H3 Reconstruction — run_006 + run_007 (epitope_abgen-excluded continuation)

## Scope and identity
- Task: task_004_lcat_reference_fab_cdrh3_reconstruction (original task file sha bc41fada...).
- Reference Fab is crystallization-tool **Fab1** (chains C heavy / B light), NOT the agonistic mAb 27C3; reconstruction accuracy implies no LCAT agonist activity.
- Mask: chain C IMGT 105-117 incl. insertion codes (19 residues); masked input cd5ddffc... rebuilt fresh and gated (2026-11-23).
- Native held-out H3 was unsealed ONLY after candidate freeze (s4 manifest d69b49f9..., freeze-before-eval honored).

## Executed workflows (this continuation)
1. **run_006 WF-B (agcdr_diff H3-gap input)** — TERMINAL NEGATIVE. Job 6b056214c45f4015f0eb3825 (succeeded at service level): the service renumbered the gapped VH contiguously, discarded the 19-residue gap, redesigned only present CDRs (VH H1/H2 + VL L1/L2/L3, 35 designable), sequences passthrough. **No CDR-H3 was generated in any of the 8 outputs.** Valid scientific negative (input-compatibility), consistent with the 2026-11-20 unmasked precedent. Outputs + hashes retained (out_manifest v2, 14 files).
2. **run_007 WF-C route b (CSP fold + AntiBMPNN realization)** — EXECUTED. Pep-cache gate: checkpoint flags pep_seq/pep_struct=True; released test.pkl 5bv7 entry is reference-derived (S=RDKVRWEEFNKKSGIDYAD, processed X) — **forbidden for generation**; run used NO --pep_file. Antigen surface from released test_surf.pkl disclosed as reference-derived antigen-side conditioning (same class as prior reviewer-accepted runs; no H3 information). CSP single fold (ckpt e079d3cf, df39b478, shared GPU lock, 7.7 s) of the leakage-free poly-GLY bridge complex produced a complete 126-res VH including the 19-token H3 window (output 8883c0f9...). AntiBMPNN (job 6b059ec98b9d410520f99fee after an icode-parse repair attempt 6b059dbb... preserved) designed 32 sequences in window 96-114, model antibmpnn_020.

## Results (frozen EP contract, unchanged)
- EP1 AAR: mean {metrics['EP1_AAR']['mean']}, max {metrics['EP1_AAR']['max']} (n=32, 20 unique H3)
- EP2 CAAR (12 contact positions @6.6A): mean {metrics['EP2_CAAR']['mean']}
- Structural (shared fold backbone): EP3a {round(metrics['EP3a'],2)} A (whole-Fv refold), EP3b {round(metrics['EP3b'],2)} A, EP3c {round(metrics['EP3c'],2)} A, EP4 TM {metrics['EP4']}, EP5 lDDT-bb {metrics['EP5_bb']}
- EP6/EP7: recorded unavailable-by-construction (sequence-level candidates on a placeholder-geometry fold; never zeroed)
- EP8: zero out-of-window edits by construction; fold framework is a whole-Fv refold (CSP objective), disclosed
- EP9: freeze manifest hashes/timestamps; identity-to-native flags (0 identical)

## Honest interpretation
- Structural agreement is LOW: the CSP fold is a whole-Fv refold of a placeholder-bridged complex, not a native-like reconstruction; TM 0.109 vs published 60-case mean 0.9736 reflects that this lane never saw native-like geometry. Sequence recovery (AAR 0.27) is below the published aggregate 0.4234. These are single-case results against 60-case aggregate context bands; **no reproduction claim is made**.
- Diversity caveat: route b is a single deterministic fold; the 32 candidates vary only in H3 sequence.
- Reconstruction accuracy does not establish LCAT binding or agonism.

## Excluded and historical
- epitope_abgen EXCLUDED by user (2026-11-24): 6b044b2f8e07760a3d1b018f (failed), 6b053046e20bc548f6f4fe16 (accepted/unknown, never resubmitted).
- Prior frozen pools ineligible: wf2_diffab pool (16) was generated with native H3 backbone conditioning (freeze record disclosure) — historical evidence only.

## Deliverables
designed_sequences.fasta (32), metrics.json (definitions+provenance embedded), shortlist.csv (frozen ranking), benchmark_comparison.csv (labeled bands), this report. Raw artifacts under runs/ (agcdr out, CSP fold, AntiBMPNN outputs, freeze, eval).
"""
open(NEW+'/lcat_results/report.md','w').write(report)
import os
print('report written:',os.path.getsize(NEW+'/lcat_results/report.md'),'bytes')
print(hashlib.sha256(open(NEW+'/lcat_results/report.md','rb').read()).hexdigest()[:16])
