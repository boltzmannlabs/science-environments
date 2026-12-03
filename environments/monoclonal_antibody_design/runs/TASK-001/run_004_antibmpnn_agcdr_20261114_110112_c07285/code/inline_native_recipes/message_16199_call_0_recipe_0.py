# Quick check: does 1N8Z use insertion codes in VH (Kabat-style) or strict sequential numbering?
from collections import defaultdict
icodes = defaultdict(set)
nums = defaultdict(list)
for ln in open("1n8z.pdb"):
    if ln.startswith("ATOM"):
        ch, ic = ln[21], ln[26]
        nums[ch].append(int(ln[22:26]))
        if ic != " ":
            icodes[ch].add((int(ln[22:26]), ic))
for ch in sorted(nums):
    uniq = sorted(set(nums[ch]))
    print(ch, "range", uniq[0], "-", uniq[-1], "distinct nums:", len(uniq), "icodes:", sorted(icodes[ch]) or "none")
# VH CDR check under Kabat defs if numbering is Kabat
