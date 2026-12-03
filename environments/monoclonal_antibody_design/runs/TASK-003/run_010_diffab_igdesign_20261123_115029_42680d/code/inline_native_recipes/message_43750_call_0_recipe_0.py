from pathlib import Path
script = Path('/home/boltzmann10/.sci/cache/scratch/make_figs_run004.py').read_text()
old = '''for ax, (title, vals, h, d, lim) in zip(axes.flat, panels):
    w2 = [float(iface[c][k]) for c in cands if iface[c]["workflow"] == "W2_igdesign" for k in ["best_iptm"]]
    ax.hist([float(iface[c]["best_iptm"]) for c in cands if iface[c]["workflow"] == "W3_diffab"], bins=14, alpha=0.6, label="DiffAb arm", color="#4C72B0")
    ax.hist([float(iface[c]["best_iptm"]) for c in cands if iface[c]["workflow"] == "W2_igdesign"], bins=14, alpha=0.6, label="IgDesign arm", color="#55A868")
    ax.axvline(h, ls="--", color="#C44E52", lw=1.5)
    ax.axvline(d, ls=":", color="#8172B2", lw=1.5)
    for cid in sl_ids:
        ax.plot(float(iface[cid]["best_iptm"]), 0.45, marker="*", ms=11, color="#DD8452", mec="k", mew=0.4, clip_on=False)
    ax.set_title(title + " (per-candidate values vs arms)" if "ipTM" in title else "Protenix screening ipTM by arm", fontsize=10)
    ax.set_ylabel("candidates")
'''
new = '''KEYS = {
 "Protenix screening ipTM": "best_iptm",
 "Epitope-overlap fraction (of 26)": "epitope_overlap_fraction",
 "CDR-H3/L3 pLDDT": "cdr_h3l3_plddt",
 "Paratope size": "paratope_n",
}
for ax, (title, vals, h, d, lim) in zip(axes.flat, panels):
    key = KEYS[title]
    ax.hist([float(iface[c][key]) for c in cands if iface[c]["workflow"] == "W3_diffab"], bins=14, alpha=0.6, label="DiffAb arm", color="#4C72B0")
    ax.hist([float(iface[c][key]) for c in cands if iface[c]["workflow"] == "W2_igdesign"], bins=14, alpha=0.6, label="IgDesign arm", color="#55A868")
    ax.axvline(h, ls="--", color="#C44E52", lw=1.5)
    ax.axvline(d, ls=":", color="#8172B2", lw=1.5)
    for cid in sl_ids:
        ax.plot(float(iface[cid][key]), 0.45, marker="*", ms=11, color="#DD8452", mec="k", mew=0.4, clip_on=False)
    ax.set_title(title, fontsize=10)
    ax.set_ylabel("candidates")
    lo, hi = min(vals), max(vals)
    pad = (hi - lo) * 0.08 or 0.5
    ax.set_xlim(min(lo, h, d) - pad, max(hi, h, d) + pad)
'''
assert old in script
Path('/home/boltzmann10/.sci/cache/scratch/make_figs_run004.py').write_text(script.replace(old, new))
print('fixed per-panel key mapping')