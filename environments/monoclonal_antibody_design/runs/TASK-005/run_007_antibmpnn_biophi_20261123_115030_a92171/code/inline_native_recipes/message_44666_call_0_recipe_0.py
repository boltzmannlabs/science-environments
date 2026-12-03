import zipfile, json, subprocess
from pathlib import Path
ROOT = Path("/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task5_subagent")
dst = ROOT/"raw/tc01/G3BP-F1-37"; dst.mkdir(parents=True, exist_ok=True)
with zipfile.ZipFile("/home/boltzmann10/.sci/workspace/outputs/output-16.zip") as zf: zf.extractall(dst)
r = subprocess.run(["/bin/bash","-c",f"cd {ROOT} && env -u PYTHONPATH -u PYTHONHOME -u VIRTUAL_ENV /home/boltzmann10/anaconda3/bin/python code/s04_afm_analyze.py raw/tc01/G3BP-F1-37 raw/tc01/G3BP-F1-37/G3BP-F1-37_analysis.json"], capture_output=True, text=True)
print("G3BP-F1-37 EXIT", r.returncode, r.stdout.strip()[:250], r.stderr.strip()[:150])
# summary of all 7 arms
jobs = {"CTRL-REF": "6b045803e20bc548f6f4f2d7", "CTRL-MUT1": "6b0518b98e07760a3d1b0bcc", "G3BP-F1-02": "6b0522cee20bc548f6f4fbb4", "G3BP-F1-15": "6b052cefa74792a53542b0e9", "G3BP-F1-33": "6b0532aad2a6d1483142713d", "G3BP-F1-34": "6b05370c274b4c9537b258f9", "G3BP-F1-37": "6b053b7e274b4c9537b2599a"}
summ = {}
for arm in jobs:
    if arm == "CTRL-REF":
        an = json.load(open(ROOT/"raw/tc01/s1_analysis_v3.json"))
    else:
        an = json.load(open(ROOT/f"raw/tc01/{arm}/{arm}_analysis.json"))
    summ[arm] = {"job": jobs[arm], "rank1_iptm": an["summary"]["rank1"]["iptm"], "modes": an["summary"]["modes"], "e1_retained": an["summary"]["rank1"]["e1_retained"]}
json.dump({"arm_job_map": jobs, "summary": summ}, open(ROOT/"raw/tc01/tc01_all_arms_summary.json","w"), indent=1)
for a,s in summ.items(): print(a, s["rank1_iptm"], s["modes"])