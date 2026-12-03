import json
from pathlib import Path
B = Path("/home/boltzmann10/science-environments/environments/antibody_design")
T = "task_009_trem2_scfv_design"
RES = B / f"results/{T}/run_003_epitope_abgen_local"
met = json.loads((RES/"trem2_results/metrics.json").read_text())
FIX = {"s1_cand13": 704, "s2_cand13": 824, "s3_cand36": 343}
ERR = {"s1_cand13": 160, "s2_cand13": 228, "s3_cand36": 178}

# --- bundle metrics.json ---
for c, n in FIX.items():
    cd = met["candidates"][c]
    cd["contacts_5A_erratum"] = ERR[c]
    cd["contacts_5A_erratum_note"] = "sidechain-only pairs (N/CA/C/O excluded), <=5.0A — mislabeled as all-heavy-atom; preserved as erratum"
    cd["contacts_5A"] = n
    if "boltz2" in cd and "contacts_5A" in cd["boltz2"]:
        cd["boltz2"]["contacts_5A_erratum"] = ERR[c]; cd["boltz2"]["contacts_5A"] = n
met["definitions"]["contacts_5A"] = "ALL heavy atoms incl backbone (all ATOM records), strict <5.0 A, per-atom pair count (original task009 definition, task009_r1_v2_bundle.py interface_stats)"
met["definitions"]["contacts_5A_erratum"] = "earlier values 160/228/178 were sidechain-only (backbone atoms excluded); recomputed 2026-11-16 from identical saved PDBs; matches independent root audit 704/824/343"
(RES/"trem2_results/metrics.json").write_text(json.dumps(met, indent=1) + "\n")

# --- evaluation_table.csv / reference_comparison.csv / shortlist.csv ---
import csv as _csv
def patch_csv(p, colname="contacts_5A"):
    rows = list(_csv.DictReader(open(p)))
    if not rows or colname not in rows[0]: 
        print("skip", p.name); return
    for r in rows:
        if r.get("candidate") in FIX:
            r["contacts_5A"] = str(FIX[r["candidate"]])
    with open(p, "w", newline="") as f:
        w = _csv.DictWriter(f, fieldnames=rows[0].keys()); w.writeheader(); w.writerows(rows)
    print("patched", p.name)
patch_csv(RES/"trem2_results/evaluation_table.csv")
patch_csv(RES/"trem2_results/reference_comparison.csv")
if (RES/"trem2_results/shortlist.csv").exists():
    patch_csv(RES/"trem2_results/shortlist.csv")

# --- report.md table ---
rp = RES/"report.md"; txt = rp.read_text()
txt = txt.replace("| 228 |", "| 824 |").replace("| 178 |", "| 343 |").replace("| 160 |", "| 704 |")
rp.write_text(txt)
print("report.md patched")
