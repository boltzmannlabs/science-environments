#!/usr/bin/env python
"""
Compute per-CDR amino-acid recovery (AAR) for IgDesign masked native reconstruction.

Native Utomilumab heavy-chain CDRs (from PDB 6MI2 / Utomilumab-TNFRSF9.csv):
  HCDR1 = GYSFSTYW (8 aa)
  HCDR2 = IYPGDSYT (8 aa)
  HCDR3 = ARGYGIFDY (9 aa)

AAR per CDR = fraction of positions matching the native sequence.
- 1-shot AAR: AAR of sample #0 (first generated sample).
- Best-of-100 AAR: max AAR over the 100 generated samples (per CDR),
  plus the AAR of the single best sample (highest total recovery).

Usage: python compute_aar.py <igdesign_output.csv> <scope>
  scope in {hcdr3, hcdr123}
"""
import sys
import json
import pandas as pd

NATIVE = {
    "hcdr1": "GYSFSTYW",
    "hcdr2": "IYPGDSYT",
    "hcdr3": "ARGYGIFDY",
}


def per_position_aar(sample_cdr, native_cdr):
    """Fraction of positions matching. Requires equal length (IgDesign preserves loop length)."""
    if len(sample_cdr) != len(native_cdr):
        return None, len(sample_cdr), len(native_cdr)
    matches = sum(s == n for s, n in zip(sample_cdr, native_cdr))
    return matches / len(native_cdr), len(sample_cdr), len(native_cdr)


def main():
    if len(sys.argv) < 3:
        print("Usage: compute_aar.py <output.csv> <scope>")
        sys.exit(1)
    csv_path, scope = sys.argv[1], sys.argv[2]
    df = pd.read_csv(csv_path)
    regions = ["hcdr3"] if scope == "hcdr3" else ["hcdr1", "hcdr2", "hcdr3"]
    n = len(df)
    print(f"Loaded {n} samples, scope={scope}, regions={regions}")

    # Per-sample, per-CDR AAR
    aar_records = []
    for i, row in df.iterrows():
        rec = {"sample_idx": i}
        for r in regions:
            aar, ls, ln = per_position_aar(str(row[r]), NATIVE[r])
            rec[f"{r}_aar"] = aar
            rec[f"{r}_sample"] = str(row[r])
            rec[f"{r}_native"] = NATIVE[r]
        # total recovery (sum of matched positions / total positions)
        total_match = 0
        total_pos = 0
        for r in regions:
            s, nat = str(row[r]), NATIVE[r]
            if len(s) == len(nat):
                total_match += sum(x == y for x, y in zip(s, nat))
                total_pos += len(nat)
        rec["total_aar"] = total_match / total_pos if total_pos else None
        aar_records.append(rec)

    aar_df = pd.DataFrame(aar_records)

    # 1-shot: sample 0
    one_shot = {r: aar_records[0][f"{r}_aar"] for r in regions}
    one_shot["total"] = aar_records[0]["total_aar"]

    # Best-of-100: per-CDR max over samples, and best single sample
    best_per_cdr = {r: aar_df[f"{r}_aar"].max() for r in regions}
    best_sample_idx = aar_df["total_aar"].idxmax()
    best_sample = aar_records[best_sample_idx]

    result = {
        "scope": scope,
        "n_samples": n,
        "native": {r: NATIVE[r] for r in regions},
        "one_shot": one_shot,
        "best_of_100_per_cdr_max": best_per_cdr,
        "best_sample": {
            "idx": int(best_sample_idx),
            "total_aar": best_sample["total_aar"],
            **{r: {"aar": best_sample[f"{r}_aar"], "seq": best_sample[f"{r}_sample"]} for r in regions},
        },
        "all_samples_aar": aar_records,
    }
    out_path = csv_path.replace(".csv", "_aar.json")
    with open(out_path, "w") as f:
        json.dump(result, f, indent=2)
    print(f"\n=== {scope} AAR ===")
    print(f"1-shot: {one_shot}")
    print(f"Best-of-100 per-CDR max: {best_per_cdr}")
    print(f"Best sample (idx {best_sample_idx}): total AAR={best_sample['total_aar']}")
    for r in regions:
        print(f"  {r}: {best_sample[f'{r}_sample']} (native {NATIVE[r]}, AAR {best_sample[f'{r}_aar']})")
    print(f"Saved: {out_path}")


if __name__ == "__main__":
    main()
