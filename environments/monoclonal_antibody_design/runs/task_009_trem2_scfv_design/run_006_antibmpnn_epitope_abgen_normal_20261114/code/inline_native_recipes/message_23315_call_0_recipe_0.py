from PIL import Image
import json, pathlib
B = pathlib.Path("/home/boltzmann10/science-environments/environments/antibody_design")
F = B / "benchmark/monoclonal_antibody_design/task_009_trem2_scfv_design/figures"
for n in ("results_comparison.png", "workflow_results.png"):
    im = Image.open(F / n); im.verify()
    im = Image.open(F / n)
    print(n, im.size, im.mode, "nonblank:", len(set(im.convert("L").getdata())) > 20)
# data-integrity: recompute chart groups vs sources
mx2 = json.load(open(B / "results/task_009_trem2_scfv_design/run_002_igdesign_local/metrics.json"))
mx3 = json.load(open(B / "results/task_009_trem2_scfv_design/run_003_agcdr_backbone/metrics.json"))
print("r2 sorted:", [round(s["iptm"],4) for s in sorted(mx2["v3_panel"], key=lambda s:-s["iptm"])])
print("r3 sorted:", [round(s["boltz2"]["iptm"],4) for s in sorted(mx3["samples"].values(), key=lambda s:-s["boltz2"]["iptm"])])
