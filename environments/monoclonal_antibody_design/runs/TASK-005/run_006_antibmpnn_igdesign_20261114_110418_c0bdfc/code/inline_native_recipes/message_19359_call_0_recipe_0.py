import json, os, hashlib
base="/home/boltzmann10/new_agent_scienece_env/science-environments/environments/antibody_design"
ok=[];bad=[]
def chk(c,m): (ok if c else bad).append(m)
res=f"{base}/results/task_005_gal3bp_glycan_aware_interface_refinement/gal3bp_results"
src=f"{base}/src/task_005_gal3bp_glycan_aware_interface_refinement/gal3bp_results"
for f in ("designed_sequences.fasta","metrics.json","shortlist.csv","benchmark_comparison.csv","report.md"):
    chk(os.path.exists(f"{res}/{f}"), f"task bundle {f}")
for f in ("candidates.csv","sequences.fasta","metrics.csv"):
    chk(os.path.exists(f"{res}/{f}"), f"monoclonal {f}")
chk(os.path.isdir(f"{res}/structures") and len(os.listdir(f"{res}/structures"))==4, "structures 4 PDBs")
chk(os.path.isdir(f"{res}/raw") and len(os.listdir(f"{res}/raw"))==3, "raw 3 csvs")
empty_dirs=[]
for d in ("gal3bp_w1_ref_complex/logs","gal3bp_w2_cdr_design/inputs","gal3bp_w2_cdr_design/logs","gal3bp_w3_candidate_eval/logs","gal3bp_w4_interface_sampling/inputs","gal3bp_w4_interface_sampling/logs"):
    full=f"{src}/{d}"
    if os.path.isdir(full) and not os.listdir(full): empty_dirs.append(d)
chk(not empty_dirs, f"no empty W dirs ({empty_dirs or 'none'})")
CFG=f"{base}/configs/task_005_gal3bp_glycan_aware_interface_refinement/gal3bp_results.json"
h=hashlib.sha256(open(CFG,'rb').read()).hexdigest()[:16]
chk(h in open(f"{src}/run.yaml").read(), "run.yaml hash current")
m=json.load(open(f"{res}/metrics.json"))
chk(set(m["candidates"])=={"G3BPD-14","G3BPD-04","G3BPD-17"}, "metrics.json 3 candidates")
chk(all("glycan_dsasa_A2" in c and "per_sample_interface_pairs" in c for c in m["candidates"].values()), "metrics.json glycan+persistence fields")
chk(m["controls"]["Mut1_published_comparator"]["status"]=="NOT_REPRODUCED", "Mut1 control status")
import csv
sl=list(csv.reader(open(f"{res}/shortlist.csv")))
chk(sl[0]==["candidate_id","selection_rank","supported_improvements","unresolved_criteria"], "shortlist columns")
bc=list(csv.reader(open(f"{res}/benchmark_comparison.csv")))
chk(len(bc)>=9, f"benchmark rows ({len(bc)-1})")
chk(any("Mut1" in r[0] for r in bc), "Mut1 row present")
print("PASS",len(ok),"FAIL",len(bad))
for x in bad: print(" -",x)
for x in ok: print(" +",x)