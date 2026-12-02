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
r2 = sorted(mx2["v3_panel"], key=lambda s: -s["iptm"])
r3 = sorted(mx3["samples"].values(), key=lambda s: -s["boltz2"]["iptm"])
rE = sorted(mxE["candidates"].values(), key=lambda s: -s["boltz2"]["iptm"])
best1 = 0.7969  # run_001 v2 corrected cand10

# ---- results_comparison.png: 4 lanes + reference line ----
fig, ax = plt.subplots(figsize=(11, 5.8))
lanes = [
    ("run_001\nAntiBMPNN matched (v2)", [best1, 0.7439, 0.6155, 0.3062], "#4C72B0"),
    ("run_002\nIgDesign local (v3)", [s["iptm"] for s in r2[:4]], "#55A868"),
    ("run_003\nAgCDR + AntiBMPNN local", [s["boltz2"]["iptm"] for s in r3[:4]], "#C44E52"),
    ("run_003\nepitope_abgen local (corrected)", [s["boltz2"]["iptm"] for s in rE[:3]], "#8172B2"),
]
for i, (name, vals, color) in enumerate(lanes):
    x = [i + (j - (len(vals)-1)/2) * 0.2 for j in range(len(vals))]
    ax.bar(x, vals, width=0.18, color=color, edgecolor="black", linewidth=0.4)
    for xi, v in zip(x, vals):
        ax.text(xi, v + 0.012, f"{v:.3f}", ha="center", fontsize=6.5, rotation=0)
ax.axhline(REF, color="black", linestyle="--", lw=1.2)
ax.text(3.45, REF + 0.012, "reference control 0.8987", fontsize=8, ha="right")
ax.set_xticks(range(4)); ax.set_xticklabels([l[0] for l in lanes], fontsize=8.5)
ax.set_ylabel("Boltz2 ipTM (matched protocol)", fontsize=9)
ax.set_ylim(0, 1.0)
ax.set_title("task_009 anti-TREM2 scFv design — per-candidate ipTM across design lanes", fontsize=10)
fig.tight_layout(); fig.savefig(FIG/"results_comparison.png", dpi=150); plt.close(fig)

# ---- workflow_results.png: 4-lane topology incl local epitope ----
fig, ax = plt.subplots(figsize=(12.5, 7.2)); ax.axis("off")
def box(x, y, w, h, text, fc, fs=8.5, bold=False):
    ax.add_patch(plt.Rectangle((x, y), w, h, facecolor=fc, edgecolor="black", linewidth=0.8))
    ax.text(x+w/2, y+h/2, text, ha="center", va="center", fontsize=fs, fontweight="bold" if bold else "normal")
def arrow(x1, y1, x2, y2, style="-"):
    ax.annotate("", xy=(x2, y2), xytext=(x1, y1),
                arrowprops=dict(arrowstyle="-|>", color="black", lw=1.0, linestyle=style))
box(3.9, 10.4, 5.0, 0.9, "Stage-0 verified reference scFv-TREM2 complex\n(Boltz2 control ipTM 0.8987, doc 6af92bea...)", "#FFF3CD", 9, True)
box(0.15, 8.4, 2.45, 1.25, "run_001 AntiBMPNN\n(platform)\n40 gen / 40 gated", "#DCE9F7", 8)
box(0.15, 6.6, 2.45, 1.25, "Boltz2 top-4 v2\necho-verified\nbest cand10 0.7969", "#DCE9F7", 8)
box(2.85, 8.4, 2.45, 1.25, "run_002 IgDesign local\nH-CDR123\n100 gen / 95 gated", "#DFF0D8", 8)
box(2.85, 6.6, 2.45, 1.25, "Boltz2 v3 top-4\necho-verified\nbest cand067 0.8618", "#DFF0D8", 8)
box(5.55, 8.4, 2.45, 1.25, "run_003 agCDR backbone\n+ AntiBMPNN local\n(antigen fixed context)", "#F8D7DA", 8)
box(5.55, 6.6, 2.45, 1.25, "Boltz2 top-4\necho-verified\nbest cand032 0.7413", "#F8D7DA", 8)
box(8.25, 8.4, 2.45, 1.25, "run_003 epitope_abgen\nlocal, corrected mask\n4 gen / 94 of 160 gated", "#E8DAEF", 8)
box(8.25, 6.6, 2.45, 1.25, "Boltz2 top-1 per backbone\n3 evals echo-verified\nbest s2_cand13 0.6039", "#E8DAEF", 8)
box(1.4, 4.5, 8.6, 1.15, "Completed-lane comparison (ipTM vs 0.8987 control):\n"
    f"AntiBMPNN platform -{REF-best1:.4f}   |   IgDesign local -{REF-r2[0]['iptm']:.4f}   |   agCDR local -{REF-r3[0][1] if False else r3[0]['boltz2']['iptm']:.4f}   |   epitope local -{REF-rE[0]['boltz2']['iptm']:.4f}", "#FFF3CD", 9, True)
arrow(5.0, 10.4, 1.4, 9.65); arrow(5.0, 10.4, 4.1, 9.65); arrow(5.0, 10.4, 6.8, 9.65); arrow(5.9, 10.6, 9.5, 9.65)
arrow(1.4, 8.4, 1.4, 7.85); arrow(4.1, 8.4, 4.1, 7.85); arrow(6.8, 8.4, 6.8, 7.85); arrow(9.5, 8.4, 9.5, 7.85)
arrow(1.4, 6.6, 3.2, 5.65); arrow(4.1, 6.6, 4.8, 5.65); arrow(6.8, 6.6, 6.6, 5.65); arrow(9.5, 6.6, 8.4, 5.65)
ax.set_xlim(0, 11.0); ax.set_ylim(4.2, 11.5)
ax.set_title("task_009 anti-TREM2 scFv design — four completed design lanes (remote epitope_abgen remains outcome_unknown, tracked separately)", fontsize=9.5)
fig.tight_layout(); fig.savefig(FIG/"workflow_results.png", dpi=150); plt.close(fig)
print("figures regenerated")
