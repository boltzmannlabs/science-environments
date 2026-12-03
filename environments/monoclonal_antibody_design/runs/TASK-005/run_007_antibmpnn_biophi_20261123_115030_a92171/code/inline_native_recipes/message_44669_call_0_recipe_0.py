from pathlib import Path
import json, shutil
ROOT = Path("/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task5_subagent")
src = ROOT/"raw/tc01/CTRL-MUT1/mut1_analysis.json"
dst = ROOT/"raw/tc01/CTRL-MUT1/CTRL-MUT1_analysis.json"
if src.exists() and not dst.exists(): shutil.copy(src, dst)
jobs = {"CTRL-REF": "6b045803e20bc548f6f4f2d7", "CTRL-MUT1": "6b0518b98e07760a3d1b0bcc", "G3BP-F1-02": "6b0522cee20bc548f6f4fbb4", "G3BP-F1-15": "6b052cefa74792a53542b0e9", "G3BP-F1-33": "6b0532aad2a6d1483142713d", "G3BP-F1-34": "6b05370c274b4c9537b258f9", "G3BP-F1-37": "6b053b7e274b4c9537b2599a"}
summ = {}
for arm in jobs:
    an = json.load(open(ROOT/"raw/tc01/s1_analysis_v3.json")) if arm=="CTRL-REF" else json.load(open(ROOT/f"raw/tc01/{arm}/{arm}_analysis.json"))
    summ[arm] = {"job": jobs[arm], "rank1_iptm": an["summary"]["rank1"]["iptm"], "modes": an["summary"]["modes"], "e1_retained": an["summary"]["rank1"]["e1_retained"], "antigen_range": an["summary"]["rank1"]["antigen_residues"]}
json.dump({"arm_job_map": jobs, "summary": summ, "interpretation_guards": "ipTM is model confidence, never affinity; off-E1 modes flagged, never pooled with on-E1/template evidence; CTRL-MUT1 rank1 ipTM 0.72 is an off-E1 mode consistent with the fresh-campaign 0.73 observation"}, open(ROOT/"raw/tc01/tc01_all_arms_summary.json","w"), indent=1)
for a,s in summ.items(): print(a, s["rank1_iptm"], "on-E1 models:", sum(1 for m in s["modes"].values() if m=="on-E1/template"), "/5")