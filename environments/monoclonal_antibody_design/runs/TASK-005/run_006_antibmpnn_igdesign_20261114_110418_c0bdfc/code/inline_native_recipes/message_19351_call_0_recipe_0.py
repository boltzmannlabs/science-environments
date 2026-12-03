RSLT="/home/boltzmann10/new_agent_scienece_env/science-environments/environments/antibody_design/results/task_005_gal3bp_glycan_aware_interface_refinement/gal3bp_results"
rep=open(f"{RSLT}/report.md").read()
# insert glycan + persistence sections before the Benchmark comparison section
add = """Glycan occlusion, candidates (simplified model, same conventions as reference): dSASA 222.2 A2 (G3BPD-14), 217.2 A2 (G3BPD-04), 217.5 A2 (G3BPD-17); 0 glycan-antibody clashes in all three — i.e. none of the modeled BACK-window epitopes is blocked by the N344-proximal simplified glycan.

Candidate per-sample persistence (all 5 AFM models each): interface pair counts per model vary wildly (G3BPD-14: 6/14/9/90/28; G3BPD-04: 7/13/18/36/28; G3BPD-17: 2/16/20/11/52) and 0 rank-1 pairs persist in >=3/5 models for any candidate; inter-model interface RMSD 6.1-45.3 A. The iptm gain therefore reflects a more confidently modeled interface in isolated models, NOT a reproducible binding pose across independent sampling.

"""
rep=rep.replace("## Benchmark comparison verdicts", add+"## Benchmark comparison verdicts")
open(f"{RSLT}/report.md","w").write(rep)
print("report.md updated")

# update config: add W3 persistence+glycan calls, W2/W4 inputs
import json
CFG="/home/boltzmann10/new_agent_scienece_env/science-environments/environments/antibody_design/configs/task_005_gal3bp_glycan_aware_interface_refinement/gal3bp_results.json"
cfg=json.load(open(CFG))
for s in cfg["stages"]:
    if s["stage_id"]=="W3_candidate_eval":
        s["tool_calls"].append({"call_id":"w3-glycan","tool":"glycan_dsasa.py (skill script, open_source)","purpose":"candidate-side glycan occlusion under identical conventions","source":"open_source","status":"completed","selection_reason":"task requires glycan accessibility evidence for candidates, matched to reference conventions","execution":{"environment":"conda base python + numpy"},"outputs":"gal3bp_w3_candidate_eval/outputs/glycan_dsasa_{G3BPD-14,G3BPD-04,G3BPD-17}.json","validation":"dSASA 222.2/217.2/217.5 A2, 0 clashes each; mirrored into results metrics.json","fallback":None})
        s["tool_calls"].append({"call_id":"w3-persistence","tool":"candidate_persistence.py (local)","purpose":"per-sample interface persistence + inter-model RMSD for each candidate's 5 AFM models","source":"open_source","status":"completed","selection_reason":"task requires retained per-sample results; interface stability criterion","execution":{"environment":"conda base python + Biopython"},"outputs":"gal3bp_w3_candidate_eval/outputs/candidate_per_sample_persistence.json","validation":"0 rank-1 pairs persist >=3/5 for all candidates; RMSD 6.1-45.3 A; mirrored into metrics.json","fallback":None})
cfg["completion_summary"]["remaining_requirements"]=[r for r in cfg["completion_summary"]["remaining_requirements"] if "G3BPD-17" not in r]
cfg["completion_summary"]["counts"]["task_bundle_files_complete"]=True
cfg["completion_summary"]["last_update"]="2026-11-14T19:20Z"
json.dump(cfg, open(CFG,"w"), indent=2)
import hashlib
h=hashlib.sha256(open(CFG,'rb').read()).hexdigest()[:16]
p="/home/boltzmann10/new_agent_scienece_env/science-environments/environments/antibody_design/src/task_005_gal3bp_glycan_aware_interface_refinement/gal3bp_results/run.yaml"
import re
y=re.sub(r"config_sha256_16: [0-9a-f]+", f"config_sha256_16: {h}", open(p).read())
open(p,"w").write(y)
print("config updated; run.yaml hash ->", h)