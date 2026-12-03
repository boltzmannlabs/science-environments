import os
E="/home/boltzmann10/new_agent_scienece_env/science-environments/environments/antibody_design"
base=f"{E}/results/task_005_gal3bp_glycan_aware_interface_refinement"
p=f"{base}/task_005_gal3bp_glycan_aware_interface_refinement — Results.md"
t=open(p).read()
if "run_002_igdesign_codesign" not in t:
    t=t.rstrip()+"""

## Run 002 — IgDesign CDR co-design (Boltzmann-first, open-source engine fallback)
- Engine: local IgDesign CDR inference (100 samples, fp16) → gates (97 unique pass; 3 rejected new-Cys) → top-3 by CE loss → matched AFM eval on Boltzmann (Multimer_Structure_Prediction, 3 jobs).
- Verdict: NO improvement over reference. Rank-1 iptm 0.28/0.29/0.29 (all 15 models 0.27-0.29 vs ref band 0.26-0.32); Prodigy -9.1/-8.4/-9.2 kcal/mol (ref -9.2, best ties); 0/18-22 interface pairs persist across 5 AFM models; interface RMSD 5.8-51 A. Sequence-echo verification passed for all 3 (VH/VL/AG exact).
- Glycan: simplified N344 model, 0 antibody clashes each; dSASA 217/221/213 A2.
- One voided submit (antigen corrupted in transcription, caught pre-download by payload-file diff) — logged in src run log + job_registry.json.
- Artifacts: run_002_igdesign_codesign/ (metrics.json, metrics.csv, shortlist.csv, candidates.csv x97, designed_sequences.fasta x97, sequences.fasta, structures/ x3, raw/, benchmark_comparison.csv).
"""
    open(p,"w").write(t)
ri=f"{base}/RUN_INDEX.md"
r=open(ri).read()
if "run_002" not in r:
    r=r.rstrip()+"""
| run_002_igdesign_codesign | completed | IgDesign CDR co-design (local) + matched AFM eval (Boltzmann) | top-3 of 97 gated candidates; no improvement (iptm 0.28-0.29, Prodigy -8.4/-9.1/-9.2, persistence 0) |
"""
    open(ri,"w").write(r)
print("Results.md + RUN_INDEX.md updated")