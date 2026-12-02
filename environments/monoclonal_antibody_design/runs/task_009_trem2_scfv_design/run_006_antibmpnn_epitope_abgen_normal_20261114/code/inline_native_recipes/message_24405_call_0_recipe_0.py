import json
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

BASE = Path("/home/boltzmann10/science-environments/environments/antibody_design")
T = "task_009_trem2_scfv_design"
FIG = BASE / f"benchmark/monoclonal_antibody_design/{T}/figures"
REF = 0.8987
mx2 = json.load(open(BASE / f"results/{T}/run_002_igdesign_local/metrics.json"))
mx3 = json.load(open(BASE / f"results/{T}/run_003_agcdr_backbone/metrics.json"))
mxE = json.load(open(BASE / f"results/{T}/run_003_epitope_abgen_local/trem2_results/metrics.json"))
best = {
    "AntiBMPNN platform": 0.7969,                                    # run_001 v2 cand10
    "IgDesign local": max(s["iptm"] for s in mx2["v3_panel"]),        # run_002 cand067
    "agCDR local": max(s["boltz2"]["iptm"] for s in mx3["samples"].values()),
    "epitope local": max(c["boltz2"]["iptm"] for c in mxE["candidates"].values()),
}
deltas = {k: v - REF for k, v in best.items()}
print("best:", best); print("deltas:", {k: round(v,4) for k,v in deltas.items()})
assert abs(deltas["agCDR local"] + 0.1574) < 1e-9

fig, ax = plt.subplots(figsize=(12.5, 7.2)); ax.axis("off")
def box(x, y, w, h, text, fc, fs=8.5, bold=False):
    ax.add_patch(plt.Rectangle((x, y), w, h, facecolor=fc, edgecolor="black", linewidth=0.8))
    ax.text(x+w/2, y+h/2, text, ha="center", va="center", fontsize=fs, fontweight="bold" if bold else "normal")
def arrow(x1, y1, x2, y2):
    ax.annotate("", xy=(x2, y2), xytext=(x1, y1), arrowprops=dict(arrowstyle="-|>", color="black", lw=1.0))
box(3.9, 10.4, 5.0, 0.9, "Stage-0 verified reference scFv-TREM2 complex\n(Boltz2 control ipTM 0.8987)", "#FFF3CD", 9, True)
box(0.15, 8.4, 2.45, 1.25, "run_001 AntiBMPNN\n(platform)\n40 gen / 40 gated", "#DCE9F7", 8)
box(0.15, 6.6, 2.45, 1.25, "Boltz2 top-4 v2\necho-verified\nbest cand10 0.7969", "#DCE9F7", 8)
box(2.85, 8.4, 2.45, 1.25, "run_002 IgDesign local\nH-CDR123\n100 gen / 95 gated", "#DFF0D8", 8)
box(2.85, 6.6, 2.45, 1.25, "Boltz2 v3 top-4\necho-verified\nbest cand067 0.8618", "#DFF0D8", 8)
box(5.55, 8.4, 2.45, 1.25, "run_003 agCDR backbone\n+ AntiBMPNN local\n(antigen fixed context)", "#F8D7DA", 8)
box(5.55, 6.6, 2.45, 1.25, "Boltz2 top-4\necho-verified\nbest cand032 0.7413", "#F8D7DA", 8)
box(8.25, 8.4, 2.45, 1.25, "run_003 epitope_abgen\nlocal, corrected mask\n4 gen / 94 of 160 gated", "#E8DAEF", 8)
box(8.25, 6.6, 2.45, 1.25, "Boltz2 top-1 per backbone\n3 evals echo-verified\nbest s2_cand13 0.6039", "#E8DAEF", 8)
box(1.4, 4.5, 8.6, 1.15, "Completed-lane comparison (ipTM vs 0.8987 control):\n"
    + "   |   ".join(f"{k} {v:+.4f}" for k, v in deltas.items()), "#FFF3CD", 9, True)
arrow(5.0, 10.4, 1.4, 9.65); arrow(5.0, 10.4, 4.1, 9.65); arrow(5.0, 10.4, 6.8, 9.65); arrow(5.9, 10.6, 9.5, 9.65)
arrow(1.4, 8.4, 1.4, 7.85); arrow(4.1, 8.4, 4.1, 7.85); arrow(6.8, 8.4, 6.8, 7.85); arrow(9.5, 8.4, 9.5, 7.85)
arrow(1.4, 6.6, 3.2, 5.65); arrow(4.1, 6.6, 4.8, 5.65); arrow(6.8, 6.6, 6.6, 5.65); arrow(9.5, 6.6, 8.4, 5.65)
ax.set_xlim(0, 11.0); ax.set_ylim(4.2, 11.5)
ax.set_title("task_009 anti-TREM2 scFv design — four completed design lanes (remote epitope_abgen remains outcome_unknown, tracked separately)", fontsize=9.5)
fig.tight_layout(); fig.savefig(FIG/"workflow_results.png", dpi=150); plt.close(fig)
print("workflow_results.png regenerated with deltas:", {k: f"{v:+.4f}" for k,v in deltas.items()})
