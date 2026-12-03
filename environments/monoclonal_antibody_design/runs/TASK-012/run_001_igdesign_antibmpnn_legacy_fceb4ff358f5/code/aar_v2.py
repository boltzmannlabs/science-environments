#!/usr/bin/env python3
"""Deterministic per-CDR AAR evaluator (task_012 v2).

AAR = index-wise matches / native length, within the declared mask (0-based on the
113-aa 5NGV chain-H sequence). Length mismatches are flagged and excluded from
benchmark-matched cells (reported separately as extended-scope).
"""
MASKS = {"hcdr1": (24, 31), "hcdr2": (49, 56), "hcdr3": (95, 102)}
NATIVE = {"hcdr1": "GYTFTSSY", "hcdr2": "INPVSGST", "hcdr3": "ARGGWFDY"}

def cdr_of(vh_seq, region):
    a, b = MASKS[region]
    return vh_seq[a:b+1]

def per_cdr_aar(designed_vh, region):
    a, b = MASKS[region]
    d = designed_vh[a:b+1]
    nat = NATIVE[region]
    if len(d) != len(nat):
        n = max(len(d), len(nat))
        d = d.ljust(n, "X"); nat = nat.ljust(n, "X")
        length_mismatch = True
    else:
        length_mismatch = False
    matches = sum(1 for x, y in zip(d, nat) if x == y)
    return {"matches": matches, "denominator": len(NATIVE[region]),
            "aar": matches / len(NATIVE[region]), "length_mismatch": length_mismatch,
            "designed": designed_vh[a:b+1]}

def pooled_aar(designed_vh, regions=("hcdr1", "hcdr2", "hcdr3")):
    per = {r: per_cdr_aar(designed_vh, r) for r in regions}
    matches = sum(v["matches"] for v in per.values())
    denom = sum(len(NATIVE[r]) for r in regions)
    return {"matches": matches, "denominator": denom, "aar": matches / denom,
            "per_cdr": per,
            "length_mismatch": any(v["length_mismatch"] for v in per.values())}

if __name__ == "__main__":
    import sys
    print(json.dumps(pooled_aar(sys.argv[1]), indent=1))
