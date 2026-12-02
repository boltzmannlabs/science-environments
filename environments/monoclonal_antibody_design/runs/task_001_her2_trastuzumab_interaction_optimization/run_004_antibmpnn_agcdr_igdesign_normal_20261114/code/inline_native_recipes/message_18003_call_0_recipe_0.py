# Clash proxy: heavy-atom pairs <2.2 A between antibody and HER2 in each predicted complex (both records)
import zipfile, json, os
from itertools import product

def clashes(pdb_text):
    ats = []
    for l in pdb_text.splitlines():
        if l.startswith("ATOM") and l[76:78].strip() != "H":  # heavy atoms
            ats.append((l[21], int(l[22:26]), l[17:20], float(l[30:38]), float(l[38:46]), float(l[46:54])))
    # split by chain
    her2 = [a for a in ats if a[0] == "A"]
    ab = [a for a in ats if a[0] == "B"]
    n = 0
    ab_by_x = {}
    for a in ab:
        ab_by_x.setdefault(int(a[3] // 8.0), []).append(a)
    for h in her2:
        bx = int(h[3] // 8.0)
        for bx2 in (bx - 1, bx, bx + 1):
            for a in ab_by_x.get(bx2, []):
                if (h[3]-a[3])**2 + (h[4]-a[4])**2 + (h[5]-a[5])**2 < 2.2**2:
                    n += 1
    return n

out = {}
for cid in ["REFERENCE"] + ["T001-C%03d" % i for i in range(1, 9)]:
    zdir = "inputs/boltz2_reference" if cid == "REFERENCE" else "inputs/boltz2_candidates/" + cid
    z = zipfile.ZipFile(zdir + "/pdbs_outputs.zip")
    rec = {}
    for n in z.namelist():
        if n.endswith(".pdb"):
            base = os.path.basename(n)
            rec[base] = clashes(z.read(n).decode())
    out[cid] = rec
    print(cid, out[cid])
json.dump(out, open("../../results/task_001_her2_trastuzumab_interaction_optimization/run_001_antibmpnn_matched/raw/clash_counts.json", "w"), indent=2)
