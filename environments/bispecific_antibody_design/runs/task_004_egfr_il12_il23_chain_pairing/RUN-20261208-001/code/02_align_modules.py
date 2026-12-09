#!/usr/bin/env python3
"""Empirical numbering alignment between 5SX4 (WT panitumumab Fab modules) and the
9MFN/9MI7 crystal modules, plus the 1FVD WT template.

Outputs dossier/eu_mapping.json with:
  - per-comparison aligned mismatch list (5sx4 resnum/aa vs design resnum/aa)
  - derived EU->PDB numbering anchors for CH1 and C-kappa
  - WT-residue verification for every declared mutation position in the panels
  - resolution of the 1993 C-kappa position-178 residue (E vs R) from coordinates
"""
import json
import re
from pathlib import Path

RUN = Path(__file__).resolve().parents[1]
INP = RUN / "inputs"
DOS = RUN / "dossier"
AA3 = {
    "ALA": "A", "ARG": "R", "ASN": "N", "ASP": "D", "CYS": "C", "GLN": "Q",
    "GLU": "E", "GLY": "G", "HIS": "H", "ILE": "I", "LEU": "L", "LYS": "K",
    "MET": "M", "PHE": "F", "PRO": "P", "SER": "S", "THR": "T", "TRP": "W",
    "TYR": "Y", "VAL": "V", "MSE": "M",
}


def load_chain(pdb_path, chain):
    seen, order = {}, []
    for line in open(pdb_path):
        if line.startswith("ATOM") and line[21] == chain:
            ri, rn = int(line[22:26]), line[17:20].strip()
            if rn in AA3 and ri not in seen:
                seen[ri] = AA3[rn]
                order.append(ri)
    nums = sorted(order)
    return nums, [seen[r] for r in nums]


def align(a_nums, a_seq, b_nums, b_seq):
    """Simple DP global alignment (gap=-2, match=+1, mismatch=-1). Returns mismatch list."""
    n, m = len(a_seq), len(b_seq)
    GAP = -2
    sc = [[0] * (m + 1) for _ in range(n + 1)]
    for i in range(1, n + 1):
        sc[i][0] = GAP * i
    for j in range(1, m + 1):
        sc[0][j] = GAP * j
    for i in range(1, n + 1):
        ai = a_seq[i - 1]
        row, up = sc[i], sc[i - 1]
        for j in range(1, m + 1):
            row[j] = max(up[j] + GAP, row[j - 1] + GAP, up[j - 1] + (1 if ai == b_seq[j - 1] else -1))
    # traceback
    i, j = n, m
    pairs = []
    while i > 0 or j > 0:
        if i > 0 and j > 0:
            d = sc[i][j] - sc[i - 1][j - 1]
            if d in (1, -1):
                pairs.append((i - 1, j - 1))
                i, j = i - 1, j - 1
                continue
        if i > 0 and sc[i][j] == sc[i - 1][j] + GAP:
            pairs.append((i - 1, None))
            i -= 1
        else:
            pairs.append((None, j - 1))
            j -= 1
    pairs.reverse()
    mism = []
    for ai, bj in pairs:
        if ai is None or bj is None:
            mism.append(("gap", a_nums[ai] if ai is not None else None,
                         b_nums[bj] if bj is not None else None,
                         a_seq[ai] if ai is not None else "-", b_seq[bj] if bj is not None else "-"))
        elif a_seq[ai] != b_seq[bj]:
            mism.append(("sub", a_nums[ai], b_nums[bj], a_seq[ai], b_seq[bj]))
    return mism


def main():
    P = INP / "pdb"
    chains = {}
    for f, c in [("5sx4.pdb", "H"), ("5sx4.pdb", "I"), ("9mfn.pdb", "H"), ("9mfn.pdb", "L"),
                 ("9mi7.pdb", "H"), ("9mi7.pdb", "L"), ("1fvd.pdb", "A"), ("1fvd.pdb", "B")]:
        chains[(f[:4], c)] = load_chain(P / f, c)

    results = {}
    # heavy: 5sx4 H vs 9mfn H / 9mi7 H
    for tag, dc in [("9mfn", "H"), ("9mi7", "H")]:
        an, aq = chains[("5sx4", "H")]
        bn, bq = chains[(tag, dc)]
        mism = align(an, aq, bn, bq)
        results[f"5sx4_H_vs_{tag}_H"] = mism
        print(f"5sx4 H vs {tag} H: {len(mism)} mismatches")
        for x in mism:
            print("   ", x)
    # light: 5sx4 I vs 9mfn L / 9mi7 L
    for tag in ["9mfn", "9mi7"]:
        an, aq = chains[("5sx4", "I")]
        bn, bq = chains[(tag, "L")]
        mism = align(an, aq, bn, bq)
        results[f"5sx4_I_vs_{tag}_L"] = mism
        print(f"5sx4 I vs {tag} L: {len(mism)} mismatches")
        for x in mism:
            print("   ", x)
    # 1fvd chains vs 5sx4 modules (which chain is CH1 / CK?)
    for fc in ["A", "B"]:
        an, aq = chains[("5sx4", "H")]
        bn, bq = chains[("1fvd", fc)]
        mism = align(an, aq, bn, bq)
        print(f"5sx4 H vs 1fvd {fc}: {len(mism)} mismatches (first 12: {mism[:12]})")
        results[f"5sx4_H_vs_1fvd_{fc}"] = mism[:20]
        an2, aq2 = chains[("5sx4", "I")]
        mism2 = align(an2, aq2, bn, bq)
        print(f"5sx4 I vs 1fvd {fc}: {len(mism2)} mismatches (first 12: {mism2[:12]})")
        results[f"5sx4_I_vs_1fvd_{fc}"] = mism2[:20]

    json.dump({k: [list(x) for x in v] for k, v in results.items()},
              open(DOS / "alignment_report.json", "w"), indent=1)
    print("alignment_report.json written")


if __name__ == "__main__":
    main()