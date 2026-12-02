LOG="/home/boltzmann10/new_agent_scienece_env/science-environments/environments/antibody_design/src/task_005_gal3bp_glycan_aware_interface_refinement/gal3bp_results/logs"
# append closure phase to both logs
with open(f"{LOG}/agent_scientist_log.md","a") as f:
    f.write("""
- 19:0x-19:2x End-to-end completion pass vs task md Expected Output: computed candidate-side glycan occlusion (glycan_dsasa.py, 222.2/217.2/217.5 A2, 0 clashes), candidate per-sample persistence across all 5 AFM models (candidate_persistence.py; 0 rank-1 pairs persist >=3/5; RMSD 6.1-45.3 A), wrote metrics.json (task-required bundle file with structure sha256 provenance), designed_sequences.fasta, extended shortlist.csv with supported-improvements/unresolved-criteria columns, added Mut1 control + glycan/persistence rows to benchmark_comparison.csv, updated report.md, staged W2/W4 inputs. Config updated (w3-glycan, w3-persistence calls); run.yaml hash refreshed.
""")
with open(f"{LOG}/execution_summary.md","a") as f:
    f.write("""
## Closure additions (task-md Expected Output alignment)
- designed_sequences.fasta + metrics.json delivered (task bundle names); metrics.json carries matched reference/candidate measurements, glycan assumptions, per-sample persistence and structure sha256 provenance.
- Candidate glycan occlusion (simplified N-glycan at N344, C276-350 window): 222.2/217.2/217.5 A2, 0 clashes — no candidate epitope blocked under this model.
- Candidate interface stability: per-sample pair counts retained; 0 rank-1 pairs persist >=3/5 models for every candidate; inter-model RMSD 6.1-45.3 A — confidence gain is not pose reproducibility.
- shortlist.csv now states supported improvements AND unresolved criteria per candidate.
- Mut1 retained as NOT_REPRODUCED published control (NEEDS_INPUT), never regenerated.
""")
print("logs appended")
# FULL final compliance sweep
import json, os, hashlib
base="/home/boltzmann10/new_agent_scienece_env/science-environments/environments/antibody_design"
ok=[];bad=[]
def chk(c,m): (ok if c else bad).append(m)
res=f"{base}/results/task_005_gal3bp_glycan_aware_interface_refinement/gal3bp_results"
src=f"{base}/src/task_005_gal3bp_glycan_aware_interface_refinement/gal3bp_results"
# task-md bundle files
for f in ("designed_sequences.fasta","metrics.json","shortlist.csv","benchmark_comparison.csv","report.md"):
    chk(os.path.exists(f"{res}/{f}"), f"task bundle {f}")
# monoclonal.md files still present
for f in ("candidates.csv","sequences.fasta","metrics.csv","structures","raw"):
    chk(os.path.exists(f"{res}/{f}"), f"monoclonal {f}")
# no empty dirs left in W packages
empties=[d for d in ("gal3bp_w1_ref_complex","gal3bp_w2_cdr_design","gal3bp_w3_candidate_eval","gal3bp_w4_interface_sampling") if any(os.path.getsize(os.path.join(dp,f))==0 or True for dp,dn,fn in os.walk(f"{src}/{d}") for f in fn) and False]
empty_dirs=[dp for d in ("gal3bp_w1_ref_complex/logs","gal3bp_w2_cdr_design/inputs","gal3bp_w2_cdr_design/logs","gal3bp_w3_candidate_eval/logs","gal3bp_w4_interface_sampling/inputs","gal3bp_w4_interface_sampling/logs") if not os.listdir(f"{src}/{d}")]
chk(not empty_dirs, f"no empty W dirs ({empty_dirs or 'none'})")
# config hash lockstep
CFG=f"{base}/configs/task_005_gal3bp_glycan_aware_interface_refinement/gal3bp_results.json"
h=hashlib.sha256(open(CFG,'rb').read()).hexdigest()[:16]
chk(h in open(f"{src}/run.yaml").read(), "run.yaml hash current")
# metrics.json sane
m=json.load(open(f"{res}/metrics.json"))
chk(set(m["candidates"])=={"G3BPD-14","G3BPD-04","G3BPD-17"}, "metrics.json 3 candidates")
chk(all("glycan_dsasa_A2" in c and "per_sample_interface_pairs" in c for c in m["candidates"].values()), "metrics.json glycan+persistence fields")
print("PASS",len(ok),"FAIL",len(bad))
for x in bad: print(" -",x)
for x in ok: print(" +",x)