import csv, json, re
# survey record-1 and record-2 epitope residue ranges across all 9 prodigy.csv
import os
for cid in ["REFERENCE"] + ["T001-C%03d" % i for i in range(1, 9)]:
    rows = list(csv.DictReader(open("inputs/prodigy/%s/prodigy.csv" % cid)))
    out = {}
    for r in rows:
        nums = sorted(set(int(x) for x in re.findall(r"([A-Z]+)\s+(\d+)", r["chain_A of AB"]) for _ in [0] for x in [None]) ) # placeholder
    # simpler: extract ints from chain_A string
    for r in rows:
        nums = sorted(set(int(m.group(1)) for m in re.finditer(r"[A-Z]{3}\s+(\d+)", r["chain_A of AB"])))
        out[r["id"]] = (nums[0], nums[-1], len(nums))
    print(cid, out)
