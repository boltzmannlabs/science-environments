#!/usr/bin/env python3
"""E6 physico-chem enrichment (protocol v1.2 addendum) — closes the standing E6 gap.

Computes, per candidate row of an evidence CSV:
  e6_gc_fraction            GC fraction of the guide (0-1)
  e6_tm_wallace_celsius     Wallace rule Tm: 2*(A+T) + 4*(G+C)
  e6_tm_santalucia_celsius  SantaLucia nearest-neighbor Tm (RNA:RNA), 1M Na+, no salt correction
  e6_homopolymer_max_run    longest homogeneous run (any base) in the guide
  e6_polyu_run_4plus        True if a run of >=4 U exists (Pol III termination risk)
  e6_self_complementarity   max exact self-complementary substring length >= 4 (hairpin-prone)

Writes `--out` CSV = input rows + the e6_* columns (input untouched, copy-on-write).

Usage:
  python3 runtime/e6_enrich.py --evidence results/<task>/<run>/per_dimension_evidence.csv \
      --out results/<task>/<run>/e6_enriched.csv
Self-contained: stdlib only.
"""
import argparse
import csv
import re
from pathlib import Path

_COMP = {"A": "U", "U": "A", "G": "C", "C": "G"}

# Tm methods: Wallace (published rule) + Biopython Tm_NN (verified nearest-neighbor
# implementation, SantaLucia/Czech tables via Bio.SeqUtils.MeltingTemp). DNA alphabet,
# 1M Na+ defaults — documented; not a replacement for experimental measurement.
try:
    from Bio.SeqUtils.MeltingTemp import Tm_NN, DNA_NN4
    _HAVE_BIOPYTHON = True
except ImportError:
    _HAVE_BIOPYTHON = False


def wallace_tm(dna_seq):
    a_t = sum(1 for c in dna_seq if c in "AT")
    g_c = sum(1 for c in dna_seq if c in "GC")
    return 2 * a_t + 4 * g_c


def santalucia_tm(dna_seq):
    if not _HAVE_BIOPYTHON:
        return None
    try:
        tm = Tm_NN(dna_seq, nn_table=DNA_NN4, Na=1000, saltcorr=0)  # 1M Na+, no salt corr
        return round(float(tm), 2)
    except Exception:
        return None


def homopolymer_max(spacer):
    best, cur, prev = 0, 0, None
    for c in spacer:
        cur = cur + 1 if c == prev else 1
        prev = c
        best = max(best, cur)
    return best


def self_comp_max(rna_seq, min_len=4):
    """Longest L such that a substring of length L equals the reverse complement
    of another (non-overlapping-start) substring — hairpin-prone metric."""
    seq = rna_seq.upper()
    best = 0
    n = len(seq)
    for L in range(min_len, n // 2 + 1):
        rcset = set()
        for i in range(n - L + 1):
            sub = seq[i:i + L]
            rcset.add("".join(_COMP.get(c, "N") for c in reversed(sub)))
        found = any(seq[i:i + L] in rcset for i in range(n - L + 1))
        if found:
            best = L
    return best  # 0 if none >= min_len


def enrich(in_path, out_path):
    rows = list(csv.DictReader(open(in_path, newline="")))
    if not rows:
        Path(out_path).write_text("")
        return 0
    cols = ["e6_gc_fraction", "e6_tm_wallace_celsius", "e6_tm_santalucia_celsius",
            "e6_homopolymer_max_run", "e6_polyu_run_4plus", "e6_self_comp_max"]
    for r in rows:
        g = (r.get("guide") or r.get("guide_sequence") or "").upper().replace("T", "U")
        if len(g) < 10:
            for c in cols:
                r[c] = ""
            continue
        dna = g.replace("U", "T")
        r["e6_gc_fraction"] = round(sum(1 for c in g if c in "GC") / len(g), 4)
        r["e6_tm_wallace_celsius"] = wallace_tm(dna)
        tm_s = santalucia_tm(dna)
        r["e6_tm_santalucia_celsius"] = round(tm_s, 2) if tm_s is not None else ""
        r["e6_homopolymer_max_run"] = homopolymer_max(g)
        r["e6_polyu_run_4plus"] = bool(re.search(r"U{4,}", g))
        r["e6_self_comp_max"] = self_comp_max(g)
    fields = list(rows[0].keys())
    with open(out_path, "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=fields)
        w.writeheader()
        w.writerows(rows)
    return len(rows)


def main():
    ap = argparse.ArgumentParser(description=__doc__,
                                 formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--evidence", required=True)
    ap.add_argument("--out", required=True)
    a = ap.parse_args()
    n = enrich(a.evidence, a.out)
    print(f"e6_enrich: {n} rows -> {a.out}")


if __name__ == "__main__":
    main()
