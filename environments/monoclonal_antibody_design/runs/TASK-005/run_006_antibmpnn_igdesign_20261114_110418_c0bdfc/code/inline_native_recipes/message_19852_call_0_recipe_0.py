import os
E="/home/boltzmann10/new_agent_scienece_env/science-environments/environments/antibody_design"
# update the two §6-index deliverables
p=f"{E}/results/task_005_gal3bp_glycan_aware_interface_refinement/gal3bp_results — Results.md"
t=open(p).read()
if "run_002" not in t:
    t=t.rstrip()+"""

## Run 002 — IgDesign CDR co-design (Boltzmann-first, open-source engine)
- Engine: local IgDesign CDR inference (100 samples, fp16) → gates (97 unique pass) → top-3 matched AFM eval on Boltzmann (Multimer_Structure_Prediction).
- Verdict: NO improvement. Rank-1 iptm 0.28-0.29 (ref band 0.26-0.32); Prodigy -8.4 to -9.2 kcal/mol (ref -9.2, best ties); 0/18-22 interface pairs persist across AFM models; interface RMSD up to 51 A. Sequence-echo verification passed for all three.
- One voided submit (corrupted antigen, caught pre-download) — see src run log.
- Artifacts: ../run_002_igdesign_codesign/ (metrics.json, shortlist.csv, candidates.csv: 97, designed_sequences.fasta, structures/, raw/, benchmark_comparison.csv).
"""
    open(p,"w").write(t)
    print("Results.md updated")
else:
    print("already present")
# also check task_005 needs a run index update
tp=f"{E}/src/task_005_gal3bp_glycan_aware_interface_refinement/run_index.json"
print(open(tp).read() if os.path.exists(tp) else "no run_index.json")