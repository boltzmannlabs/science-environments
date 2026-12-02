import csv, json
REF_VH121 = "EVQLLESGGGLVSPGGSLRLSCAASGFTFSYYYMGWVRQAPGKGLEWVSGISPSSGYTYYADSVKGRFTISRDNSKNTLYLQMNSLRAEDTAVYYCARYYYGYYYSHMDYWGQGTLVTVSS"
REF_VL = "DIQMTQSPSSLSASVGDRVTITCRASQSISSYLNWYQQKPGKAPKLLIYAASSLQSGVPSRFSGSGSGTDFTLTISSLQPEDFATYYCQQSRSGLHTFGQGTKLEIK"
LINKER = "GGGGSGGGGSGGGGS"; STUB = "SM"
H_MASK = set(range(26,34)) | set(range(51,59)) | set(range(97,111))  # 1-based 121-num
L_MASK = set(range(27,33)) | {50,51,52} | set(range(89,98))

rows = list(csv.DictReader(open("/home/boltzmann10/science-environments/environments/antibody_design/results/task_009_trem2_scfv_design/run_003_agcdr_backbone/raw/antibmpnn_local_run5/antibmpnn_results.csv")))
out, seen = [], set()
for i, r in enumerate(rows):
    h, l = r["heavy_chain"], r["light_chain"]
    assert len(h) == 121 and len(l) == 107
    hd = [(p+1, h[p], REF_VH121[p]) for p in range(121) if h[p] != REF_VH121[p]]
    ld = [(p+1, l[p], REF_VL[p]) for p in range(107) if l[p] != REF_VL[p]]
    g = {"G1_mask_H": all(p in H_MASK for p,_,_ in hd),
         "G2_mask_L": all(p in L_MASK for p,_,_ in ld),
         "G3_no_new_cys": "C" not in "".join(h[p-1] for p,_,_ in hd) + "".join(l[p-1] for p,_,_ in ld),
         "G4_unique": (h,l) not in seen}
    passed = all(g.values())
    if passed: seen.add((h,l))
    out.append({"idx": i, "h_diffs": len(hd), "l_diffs": len(ld), "gates": g, "pass": passed,
                "vh121": h, "vl": l, "scfv245": STUB + h + LINKER + l})
npass = sum(1 for r in out if r["pass"])
passed = sorted([r for r in out if r["pass"]], key=lambda r: (r["h_diffs"]+r["l_diffs"], r["idx"]))
top4 = passed[:4]
res = {"n_generated": len(rows), "n_pass": npass, "n_unique": len(seen),
       "numbering": "H=121 (SM-stripped, platform convention), L=107; mask H 26-33,51-58,97-110; L 27-32,50-52,89-97",
       "top4": [{"idx": r["idx"], "h_diffs": r["h_diffs"], "l_diffs": r["l_diffs"], "scfv245": r["scfv245"]} for r in top4]}
base = "/home/boltzmann10/science-environments/environments/antibody_design/src/task_009_trem2_scfv_design/run_003_agcdr_backbone/outputs"
json.dump(res, open(f"{base}/gate_report.json", "w"), indent=1)
with open(f"{base}/candidates_gated.csv", "w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=["idx","h_diffs","l_diffs","pass","vh121","vl"])
    w.writeheader()
    for r in out: w.writerow({k: r[k] for k in w.fieldnames})
print("gates:", npass, "/", len(rows), "pass; unique:", len(seen))
for t in top4:
    print(f"cand{t['idx']:03d} h={t['h_diffs']} l={t['l_diffs']} scfv_len={len(t['scfv245'])}")
    assert len(t["scfv245"]) == 245
