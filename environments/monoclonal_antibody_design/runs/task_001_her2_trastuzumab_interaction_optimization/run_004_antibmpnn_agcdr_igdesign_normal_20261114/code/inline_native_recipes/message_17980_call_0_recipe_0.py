import csv, re
for cid in ["REFERENCE"] + ["T001-C%03d" % i for i in range(1, 9)]:
    rows = list(csv.DictReader(open("inputs/prodigy/%s/prodigy.csv" % cid)))
    out = {}
    for r in rows:
        nums = sorted(set(int(m.group(1)) for m in re.finditer(r"[A-Z]{3}\s+(\d+)", r["chain_A of AB"])))
        out[r["id"]] = (nums[0], nums[-1], len(nums))
    print(cid, out)
