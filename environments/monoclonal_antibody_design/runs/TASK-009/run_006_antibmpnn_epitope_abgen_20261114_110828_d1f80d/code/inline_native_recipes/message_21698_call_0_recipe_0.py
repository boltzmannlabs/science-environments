import os, subprocess
RES = "/home/boltzmann10/science-environments/environments/antibody_design/results/task_009_trem2_scfv_design/run_001_antibmpnn_matched"
# regenerate CHECKSUMS (report.md added after first pass)
lines = []
for root, _, files in os.walk(RES + "/trem2_results"):
    for f in sorted(files):
        if f == "CHECKSUMS.sha256":
            continue
        p = os.path.join(root, f)
        h = subprocess.run(["sha256sum", p], capture_output=True, text=True).stdout.split()[0]
        lines.append(f"{h}  {os.path.relpath(p, RES + '/trem2_results')}")
open(RES + "/trem2_results/CHECKSUMS.sha256", "w").write("\n".join(sorted(lines)) + "\n")
# verify checksums
v = subprocess.run(["sha256sum", "-c", "CHECKSUMS.sha256"], cwd=RES + "/trem2_results", capture_output=True, text=True)
print("checksum verify:", v.stdout.count("OK"), "files OK;", v.stderr.strip() or "no errors")
# top-level results report.md for the run (spec requires report.md in bundle; also mirror at run root as prior lanes did)
print("\nbundle contents:")
for root, _, files in os.walk(RES + "/trem2_results"):
    for f in sorted(files):
        print(" ", os.path.relpath(os.path.join(root, f), RES + "/trem2_results"))
