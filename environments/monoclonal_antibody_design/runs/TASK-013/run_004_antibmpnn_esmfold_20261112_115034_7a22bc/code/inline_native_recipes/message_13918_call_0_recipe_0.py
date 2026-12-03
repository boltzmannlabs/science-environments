import csv

outdir = '/home/boltzmann10/agent_scientist_boltpro_tols_scitenist_modify/science-environments/environments/antibody_design/results/task_013_c5_igdesign_cdr_redesign'

rows = [
  ["metric","scope","region","our_value","benchmark_value","status","notes"],
  ["AAR 1-shot (mean)","HCDR3-only","HCDR3","0.3480","0.4828","computed_new_run","AntiBMPNN T=0.1 vs benchmark inverse-folding 1-shot"],
  ["AAR best-of-N","HCDR3-only","HCDR3","0.6000 (N=100)","0.5333 (N=62)","computed_new_run","benchmark N=62 released samples, not 100"],
  ["AAR 1-shot (mean)","HCDR123","HCDR3","0.3300","0.4776","computed_new_run",""],
  ["AAR best-of-N","HCDR123","HCDR3","0.5333 (N=100)","0.5333 (N=67)","computed_new_run",""],
  ["AAR 1-shot (mean)","HCDR123","HCDR1","0.6250","0.6250","computed_new_run","identical: all samples recover 5/8 native residues"],
  ["AAR 1-shot (mean)","HCDR123","HCDR2","0.6975","0.7500","computed_new_run",""],
  ["AAR best","HCDR123","HCDR2","1.0000","1.0000","computed_new_run","full native HCDR2 recovered in some samples"],
  ["scRMSD HCDR3 (best candidate)","HCDR3-only","HCDR3","1.590 A (s063)","0.88 A (ESMFold best-of)","computed_new_run","Boltz2 predictor; benchmark uses ABB2/ABB3/ABB3-LM/ESMFold - not directly comparable"],
  ["scRMSD Fv (best candidate)","HCDR3-only","Fv","0.479 A (s063)","~0.4-0.6 A","computed_new_run","Boltz2 predictor"],
  ["KD (nM)","both","binding","not measurable","0.057 (positive control)","unresolved","requires experimental SPR/BLI"],
  ["Binder classification","both","binding","not measurable","yes (positive control)","unresolved","requires experimental binding assay"],
]
with open(f'{outdir}/benchmark_comparison.csv', 'w', newline='') as f:
    csv.writer(f).writerows(rows)
print("wrote benchmark_comparison.csv")
