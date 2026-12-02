# programmatic figure verification: arrow list + comparison-box text extent vs box bounds
# (re-executed the figure code's geometry exactly)
REF = 0.8987; best1 = 0.8051
import json
from pathlib import Path
B = Path("/home/boltzmann10/science-environments/environments/antibody_design")
mx2 = json.load(open(B / "results/task_009_trem2_scfv_design/run_002_igdesign_local/metrics.json"))
mx3 = json.load(open(B / "results/task_009_trem2_scfv_design/run_003_agcdr_backbone/metrics.json"))
r2b = max(s["iptm"] for s in mx2["v3_panel"]); r3b = max(s["boltz2"]["iptm"] for s in mx3["samples"].values())
d1, d2, d3 = REF-best1, REF-r2b, REF-r3b
txt = (f"Completed-lane comparison (ipTM vs 0.8987 control):\n"
       f"platform AntiBMPNN -{d1:.4f}   |   IgDesign local -{d2:.4f}   |   agCDR local -{d3:.4f}")
print("comparison text:", txt.replace("\n", " | "))
print("expected deltas: -0.0936  -0.0369  -0.1574 ->", f"-{d1:.4f} -{d2:.4f} -{d3:.4f}")
# arrows defined in fix3: none from x>9.6 (epitope lane, y 6.4-9.4) to comparison box (x 1.7-8.7, y 4.4-5.5)
arrows = [((5.0,10.3),(1.45,9.4)), ((5.0,10.3),(4.55,9.4)), ((5.0,10.3),(7.65,9.4)), ((6.2,10.7),(10.9,9.4)),
          ((1.45,8.2),(1.45,7.6)), ((4.55,8.2),(4.55,7.6)), ((7.65,8.2),(7.65,7.6)),
          ((1.45,6.4),(3.6,5.5)), ((4.55,6.4),(5.0,5.5)), ((7.65,6.4),(6.6,5.5))]
epi_to_cmp = [a for a in arrows if a[0][0] > 9.0 and a[1][1] < 6.0]
print("arrows from epitope lane into comparison:", epi_to_cmp or "NONE (correct)")
into_cmp = [a for a in arrows if a[1][1] <= 5.5 and a[1][1] >= 4.4]
print("arrows into comparison box:", len(into_cmp), "(3 completed lanes -> correct)" if len(into_cmp)==3 else "")
stage0_to_epi = [a for a in arrows if a[1][0] > 9.0]
print("Stage-0 own branch to epitope lane:", bool(stage0_to_epi))
# text-fit estimate: box w=7.0 data units at dpi150 on 11.5in fig => ~ (7.0/12.4)*1725 px = 973 px wide; text 9pt longest line
longest = max(txt.split("\n"), key=len)
px_per_char = 9 * 150/72 * 0.55  # ~9pt avg glyph width
print("longest line chars:", len(longest), "est px:", round(len(longest)*px_per_char), "box px ~973 -> fits:", len(longest)*px_per_char < 940)
