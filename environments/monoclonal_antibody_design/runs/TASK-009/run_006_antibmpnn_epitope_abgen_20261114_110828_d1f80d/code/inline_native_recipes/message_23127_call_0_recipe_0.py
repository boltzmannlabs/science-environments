import csv, json
REF_VH123 = "SMEVQLLESGGGLVSPGGSLRLSCAASGFTFSYYYMGWVRQAPGKGLEWVSGISPSSGYTYYADSVKGRFTISRDNSKNTLYLQMNSLRAEDTAVYYCARYYYGYYYSHMDYWGQGTLVTVSS"
REF_VL = "DIQMTQSPSSLSASVGDRVTITCRASQSISSYLNWYQQKPGKAPKLLIYAASSLQSGVPSRFSGSGSGTDFTLTISSLQPEDFATYYCQQSRSGLHTFGQGTKLEIK"
LINKER = "GGGGSGGGGSGGGGS"
# H chain in input is 123-aa WITH SM stub; CDR mask (1-based, 123-num): 28-35,53-60,99-112
H_MASK = set(range(28,36)) | set(range(53,61)) | set(range(99,113))
L_MASK = set(range(27,33)) | {50,51,52} | set(range(89,98))

rows = list(csv.DictReader(open("/home/boltzmann10/science-environments/environments/antibody_design/results/task_009_trem2_scfv_design/run_003_agcdr_backbone/raw/antibmpnn_local_run5/antibmpnn_results.csv")))
print("rows:", len(rows), "cols:", list(rows[0].keys()))
out, seen = [], set()
for i, r in enumerate(rows):
    h, l = r["heavy_chain"], r["light_chain"]
    assert len(h) == 123 and len(l) == 107, (i, len(h), len(l))
    hd = [(p+1, h[p], REF_VH123[p]) for p in range(123) if h[p] != REF_VH123[p]]
    ld = [(p+1, l[p], REF_VL[p]) for p in range(107) if l[p] != REF_VL[p]]
    g = {
        "G1_mask_H": all(p in H_MASK for p, _, _ in hd),
        "G2_mask_L": all(p in L_MASK for p, _, _ in ld),
        "G3_no_new_cys": "C" not in "".join(h[p-1] for p, _, _ in hd) + "".join(l[p-1] for p, _, _ in ld),
        "G4_unique": (h, l) not in seen,
    }
    passed = all(g.values())
    if passed: seen.add((h, l))
    out.append({"idx": i, "h_diffs": len(hd), "l_diffs": len(ld), "gates": g, "pass": passed,
                "vh123": h, "vl": l, "scfv245": h + LINKER + l})
npass = sum(1 for r in out if r["pass"])
passed = [r for r in out if r["pass"]]
# top-4: fewest total CDR mutations (matches run_001 philosophy of minimal edits)
passed.sort(key=lambda r: (r["h_diffs"] + r["l_diffs"], r["idx"]))
top4 = passed[:4]
res = {"n_generated": len(rows), "n_pass": npass, "n_unique": len(seen),
       "top4": [{"idx": r["idx"], "h_diffs": r["h_diffs"], "l_diffs": r["l_diffs"], "scfv245": r["scfv245"]} for r in top4]}
base = "/home/boltzmann10/science-environments/environments/antibody_design/src/task_009_trem2_scfv_design/run_003_agcdr_backbone/outputs"
import os; os.makedirs(base, exist_ok=True)
json.dump(res, open(f"{base}/gate_report.json", "w"), indent=1)
with open(f"{base}/candidates_gated.csv", "w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=["idx", "h_diffs", "l_diffs", "pass", "vh123", "vl"])
    w.writeheader()
    for r in out: w.writerow({k: r[k] for k in w.fieldnames})
print("gates:", npass, "pass /", len(rows), "| unique:", len(seen))
for t in top4:
    print(f"cand{t['idx']:03d} h_diffs={t['h_diffs']} l_diffs={t['l_diffs']} len_scfv={len(t['scfv245'])}")
