script = '''#!/usr/bin/env python3
"""run_004 comparison figures (results_comparison.png, workflow_results.png)."""
import csv, json
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

ROOT = "/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task3_subagent/task_003_pd1_framework_guided_cdr_design/run_004_diffab_igdesign_comparison"
OUT = ROOT + "/runs/EVAL"
FIGDIR = "/home/boltzmann10/new_agent_scienece_env/science-environments/environments/antibody_design/benchmark/monoclonal_antibody_design/task_003_pd1_framework_guided_cdr_design/figures"

iface = {r["candidate_id"]: r for r in csv.DictReader(open(OUT + "/ev_iface.csv"))}
ref = {r["candidate_id"]: r for r in csv.DictReader(open(OUT + "/ev_refine_scores_v2.csv"))}
bz = json.load(open(OUT + "/ev_boltz2/bz_summary_run004_v2.json"))["scores"]
sl = list(csv.DictReader(open(ROOT + "/pd1_results/shortlist.csv")))
sl_ids = [r["candidate_id"] for r in sl]
cands = [c for c in iface if not c.startswith("comparator")]
h965, d12 = iface["comparator_H965"], iface["comparator_D12"]

# ---- Fig 1: results_comparison.png (2x2) ----
fig, axes = plt.subplots(2, 2, figsize=(11, 8))
panels = [
 ("Protenix screening ipTM", [float(iface[c]["best_iptm"]) for c in cands], float(h965["best_iptm"]), float(d12["best_iptm"]), (0.55, 0.88)),
 ("Epitope-overlap fraction (of 26)", [float(iface[c]["epitope_overlap_fraction"]) for c in cands], float(h965["epitope_overlap_fraction"]), float(d12["epitope_overlap_fraction"]), (-0.02, 1.0)),
 ("CDR-H3/L3 pLDDT", [float(iface[c]["cdr_h3l3_plddt"]) for c in cands], float(h965["cdr_h3l3_plddt"]), float(d12["cdr_h3l3_plddt"]), (70, 100)),
 ("Paratope size", [float(iface[c]["paratope_n"]) for c in cands], float(h965["paratope_n"]), float(d12["paratope_n"]), (0, 60)),
]
for ax, (title, vals, h, d, lim) in zip(axes.flat, panels):
    w2 = [float(iface[c][k]) for c in cands if iface[c]["workflow"] == "W2_igdesign" for k in ["best_iptm"]]
    ax.hist([float(iface[c]["best_iptm"]) for c in cands if iface[c]["workflow"] == "W3_diffab"], bins=14, alpha=0.6, label="DiffAb arm", color="#4C72B0")
    ax.hist([float(iface[c]["best_iptm"]) for c in cands if iface[c]["workflow"] == "W2_igdesign"], bins=14, alpha=0.6, label="IgDesign arm", color="#55A868")
    ax.axvline(h, ls="--", color="#C44E52", lw=1.5)
    ax.axvline(d, ls=":", color="#8172B2", lw=1.5)
    for cid in sl_ids:
        ax.plot(float(iface[cid]["best_iptm"]), 0.45, marker="*", ms=11, color="#DD8452", mec="k", mew=0.4, clip_on=False)
    ax.set_title(title + " (per-candidate values vs arms)" if "ipTM" in title else "Protenix screening ipTM by arm", fontsize=10)
    ax.set_xlim(0.5, 0.9); ax.set_ylabel("candidates")
fig.suptitle("run_004 PD-1 candidates: value distributions by arm (dashed=H965, dotted=D12, stars=shortlist)", fontsize=11)
axes[0,0].legend(fontsize=8)
fig.tight_layout()
fig.savefig(FIGDIR + "/results_comparison_run004.png", dpi=150)
plt.close(fig)

# ---- Fig 2: workflow_results.png ----
fig, ax = plt.subplots(figsize=(11, 4.5))
ax.axis("off")
boxes = [
 (0.02, 0.72, "Frozen stage-0\\nframework+pose\\n(aa5b18a9/acf76ca9)", "#DDF0F7"),
 (0.26, 0.72, "D1 DiffAb\\nseed 20261123\\n32->32 unique", "#D5E8D4"),
 (0.26, 0.28, "D2 IgDesign fp16\\nseeds 2000-2031\\n32->30 unique", "#D5E8D4"),
 (0.50, 0.50, "C1 gates + pool\\n55/62 pass\\n48 records", "#FFF2CC"),
 (0.68, 0.72, "E1 screening\\nseed 101 x5\\n48/48", "#FDE7CF"),
 (0.68, 0.28, "E3 seqmetrics\\n0 near-duplicates", "#FDE7CF"),
 (0.86, 0.50, "S1 frozen selection\\nstrict 8 / fill 10\\n18:54:26Z", "#F8CECC"),
]
for x, y, t, c in boxes:
    ax.add_patch(plt.Rectangle((x, y-0.16), 0.16, 0.34, transform=ax.transAxes, fc=c, ec="k", lw=0.8))
    ax.text(x+0.08, y, t, transform=ax.transAxes, ha="center", va="center", fontsize=7.5)
ax.annotate("", xy=(0.26, 0.85), xytext=(0.18, 0.85), arrowprops=dict(arrowstyle="->"))
ax.annotate("", xy=(0.26, 0.45), xytext=(0.18, 0.72), arrowprops=dict(arrowstyle="->"))
ax.annotate("", xy=(0.50, 0.62), xytext=(0.42, 0.80), arrowprops=dict(arrowstyle="->"))
ax.annotate("", xy=(0.50, 0.55), xytext=(0.42, 0.40), arrowprops=dict(arrowstyle="->"))
ax.annotate("", xy=(0.68, 0.75), xytext=(0.66, 0.66), arrowprops=dict(arrowstyle="->"))
ax.annotate("", xy=(0.86, 0.60), xytext=(0.84, 0.70), arrowprops=dict(arrowstyle="->"))
ax.text(0.5, 0.02, "then E4 refinement (10 x 15 poses) -> E5 Boltz2 concordance (discordant, preserved) -> R1 C9-label-guarded bundle", transform=ax.transAxes, ha="center", fontsize=8)
ax.set_title("run_004 executed workflow (two-arm matched comparison)", fontsize=11)
fig.tight_layout()
fig.savefig(FIGDIR + "/workflow_results_run004.png", dpi=150)
print("figures written")
'''
from pathlib import Path
Path('/home/boltzmann10/.sci/cache/scratch/make_figs_run004.py').write_text(script)
print('script written')