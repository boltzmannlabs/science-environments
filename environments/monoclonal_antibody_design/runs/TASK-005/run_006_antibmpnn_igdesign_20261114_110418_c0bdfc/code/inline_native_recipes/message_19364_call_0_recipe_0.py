# Final full sweep + refresh the Results.md summary deliverable with closure additions
import json, os, hashlib, csv
base="/home/boltzmann10/new_agent_scienece_env/science-environments/environments/antibody_design"
res=f"{base}/results/task_005_gal3bp_glycan_aware_interface_refinement/gal3bp_results"
src=f"{base}/src/task_005_gal3bp_glycan_aware_interface_refinement/gal3bp_results"
ok=[];bad=[]
def chk(c,m): (ok if c else bad).append(m)
for f in ("designed_sequences.fasta","metrics.json","shortlist.csv","benchmark_comparison.csv","report.md","candidates.csv","sequences.fasta","metrics.csv"):
    chk(os.path.exists(f"{res}/{f}"), f)
chk(len(os.listdir(f"{res}/structures"))==4 and len(os.listdir(f"{res}/raw"))==3, "structures/raw counts")
empty=[d for dp,dn,fn in os.walk(src) for d in dn if not os.listdir(os.path.join(dp,d))]
chk(not [d for d in empty if "logs" in d or "inputs" in d], f"empty logs/inputs dirs ({empty})")
CFG=f"{base}/configs/task_005_gal3bp_glycan_aware_interface_refinement/gal3bp_results.json"
h=hashlib.sha256(open(CFG,'rb').read()).hexdigest()[:16]
chk(h in open(f"{src}/run.yaml").read(), "hash lockstep")
print("SWEEP PASS",len(ok),"FAIL",len(bad),bad)

# refresh the user-facing Results.md
p=f"{base}/results/task_005_gal3bp_glycan_aware_interface_refinement/task_005_gal3bp_glycan_aware_interface_refinement — Results.md"
t=open(p).read()
t=t.replace("""W4 sampling: across 5 independent AFM ref models, 0/130 contact pairs persist in ≥3 models, interface RMSD 18-28 Å; Protenix 15 samples share no pair. No reproducible interface pose exists at predictor level for the borrowed scaffold.""",
"""W4 sampling: across 5 independent AFM ref models, 0/130 contact pairs persist in ≥3 models, interface RMSD 18-28 Å; Protenix 15 samples share no pair. No reproducible interface pose exists at predictor level for the borrowed scaffold.

Glycan occlusion (simplified N-glycan at N344, C276-350 window): reference 245.3 Å²; candidates 222.2 / 217.2 / 217.5 Å² — 0 glycan-antibody clashes in all; no candidate epitope is blocked under this model. Candidate per-sample persistence: 0 rank-1 pairs persist in ≥3/5 models for every candidate (inter-model RMSD 6.1-45.3 Å) — the iptm gain is model-local confidence, not a reproducible pose. Mut1 retained as NOT_REPRODUCED published control (NEEDS_INPUT), never regenerated.""")
t=t.replace("Full package: `results/task_005_.../gal3bp_results/` (report.md, candidates.csv, shortlist.csv, sequences.fasta, metrics.csv, benchmark_comparison.csv, structures/, raw/).",
"Full package: `results/task_005_.../gal3bp_results/` (report.md, designed_sequences.fasta, metrics.json, candidates.csv, shortlist.csv, sequences.fasta, metrics.csv, benchmark_comparison.csv, structures/ ×4, raw/ ×3).")
open(p,"w").write(t)
print("Results.md refreshed")