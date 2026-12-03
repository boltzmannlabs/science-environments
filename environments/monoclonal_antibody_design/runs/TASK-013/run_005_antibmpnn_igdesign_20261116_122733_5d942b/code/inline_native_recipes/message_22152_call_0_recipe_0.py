import csv, json
REF_VH = "QVQLVQSGAEVKKPGASVKVSCKASGYIFSNYWIQWVRQAPGQGLEWMGEILPGSGSTEYTENFKDRVTMTRDTSTSTVYMELSSLRSEDTAVYYCARYFFGSSPNWYFDVWGQGTLVTVSS"
REF_VL = "DIQMTQSPSSLSASVGDRVTITCGASENIYGALNWYQQKPGKAPKLLIYGATNLADGVPSRFSGSGSGTDFTLTISSLQPEDFATYYCQNVLNTPLTFGQGTKVEIK"
out = {}
for scope, mask in [("hcdr3only", set(range(97,112))), ("hcdr123", set(range(26,34))|set(range(51,59))|set(range(97,112)))]:
    rows = list(csv.DictReader(open(f"{scope}_unpacked/antibmpnn_results.csv")))
    vl_ok = vh_len = mask_ok = 0
    uniques = set()
    for r in rows:
        vh, vl = r["heavy_chain"], r["light_chain"]
        uniques.add(vh)
        if vl == REF_VL: vl_ok += 1
        if len(vh) == 122: vh_len += 1
        bad = [i+1 for i,(a,b) in enumerate(zip(vh,REF_VH)) if a!=b and (i+1) not in mask]
        if not bad: mask_ok += 1
    n = len(rows)
    print(f"{scope}: n={n} VL-identical {vl_ok}/{n} VH-len122 {vh_len}/{n} edits-in-mask {mask_ok}/{n} unique-VH {len(uniques)}")
    out[scope] = {"n": n, "vl_identical": vl_ok, "vh_len_122": vh_len, "edits_in_mask": mask_ok, "unique_vh": len(uniques),
                  "doc_id": "6afb34bb7fc9c7f56da82672" if scope=="hcdr3only" else "6afb34cbdc1d60e5b46010d6"}
json.dump(out, open("constraint_verification.json","w"), indent=1)
