#!/usr/bin/env python3
"""Compute per-CDR native amino-acid recovery (AAR) for task_011 IgDesign runs.

Scopes: hcdr3 (igdesign_hcdr3_1shot.csv + igdesign_hcdr3_100.csv) and
hcdr123 (igdesign_hcdr123_*.csv). The native sequence lives only in this
evaluator, never in the generation config. Writes results/raw/<scope>_aar.json.
"""
import argparse
import json
import os

HERE = os.path.dirname(os.path.abspath(__file__))
TASK = os.path.dirname(HERE)
RAW = os.path.join(TASK, "results", "raw")

NATIVE = {
    "hcdr1": "GFTFDDYA",
    "hcdr2": "INWSSGGI",
    "hcdr3": "ARDIGGFGEFYWNFGL",
}


def aar(sampled, native):
    assert len(sampled) == len(native), (len(sampled), len(native), sampled)
    return sum(a == b for a, b in zip(sampled, native)) / len(native)


def load_csv(path, scope):
    import csv
    rows = list(csv.DictReader(open(path)))
    out = []
    for i, r in enumerate(rows):
        rec = {"row": i}
        for cdr in (["hcdr3"] if scope == "hcdr3" else ["hcdr1", "hcdr2", "hcdr3"]):
            rec[cdr] = r[cdr]
            rec[cdr + "_aar"] = aar(r[cdr], NATIVE[cdr])
        # loss column if present (igdesign outputs lm/pmpnn losses)
        for k in r:
            if "loss" in k.lower():
                rec[k] = float(r[k]) if r[k] else None
        out.append(rec)
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--scope", choices=["hcdr3", "hcdr123"], required=True)
    args = ap.parse_args()

    one = load_csv(os.path.join(RAW, f"igdesign_{args.scope}_1shot.csv"), args.scope)
    pool = load_csv(os.path.join(RAW, f"igdesign_{args.scope}_100.csv"), args.scope)

    result = {
        "scope": args.scope,
        "native": {k: v for k, v in NATIVE.items()
                   if k == "hcdr3" or args.scope == "hcdr123"},
        "evaluated_positions": {"hcdr1": 8, "hcdr2": 8, "hcdr3": 16},
        "sampling": {"one_shot_samples": len(one), "pool_samples": len(pool)},
        "one_shot": one[0] if one else None,
        "pool_summary": {},
    }
    for cdr in (["hcdr3"] if args.scope == "hcdr3" else ["hcdr1", "hcdr2", "hcdr3"]):
        vals = [r[cdr + "_aar"] for r in pool]
        result["pool_summary"][cdr] = {
            "mean": sum(vals) / len(vals),
            "max": max(vals),
            "min": min(vals),
        }
    os.makedirs(RAW, exist_ok=True)
    out = os.path.join(RAW, f"igdesign_{args.scope}_aar.json")
    json.dump(result, open(out, "w"), indent=1)
    # full sample-level records retained alongside
    json.dump({"one_shot": one, "pool": pool},
              open(os.path.join(RAW, f"igdesign_{args.scope}_samples.json"), "w"),
              indent=1)
    print(json.dumps(result["pool_summary"], indent=1))
    print("1-shot:", json.dumps(result["one_shot"]))
    print("saved", out)


if __name__ == "__main__":
    main()
