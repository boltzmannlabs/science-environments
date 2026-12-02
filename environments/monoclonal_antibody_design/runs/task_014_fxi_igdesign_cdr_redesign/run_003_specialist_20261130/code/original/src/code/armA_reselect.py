#!/usr/bin/env python3
"""ALT_A_RESELECT: optimize by model cross-entropy + diversity from existing pools.

No generation. Blind/deterministic row-ID tie-break (AAR is evaluator-only,
never used in selection). Writes results/armA_selection.json.
"""
import csv, json, hashlib
from pathlib import Path

N = Path(__file__).resolve().parents[2]
PARENT = N / "inputs"
NATIVE = {"hcdr1": "GFTFSQYG", "hcdr2": "IGPSGGST", "hcdr3": "TRGGPYYYYGMDV"}
REGIONS = {"hcdr3": ["hcdr3"], "hcdr123": ["hcdr1", "hcdr2", "hcdr3"]}
REF_VH = "EVQLLESGGGLVQPGGSLRLSCAASGFTFSQYGMDWVRQAPGKGLEWVSGIGPSGGSTVYADSVKGRFTISRDNSKNTLYLQMNSLRAEDTAVYYCTRGGPYYYYGMDVWGQGTTVTVSS"
REF_VL = "DIQMTQSPSSLSASVGDRVTITCQASQDISNYLNWYQQKPGKAPKLLIYDASNLETGVPSRFSGSGSGTDFTFTISSLQPEDIATYYCQQANSFPVTFGGGTKVEIK"
POS = {"hcdr1": (25, 33), "hcdr2": (50, 58), "hcdr3": (96, 109)}


def splice(edits):
    v = list(REF_VH)
    for c, s in edits.items():
        a, b = POS[c]
        v[a:b] = list(s)
    return "".join(v)


def main():
    out = {"arm": "ALT_A_RESELECT", "selection_rule": "min sum per-CDR independent CE; deterministic row-ID tie-break; AAR evaluator only; max 6 per stratum (12 total, leaving room for Arm B under 24-variant ceiling)",
           "pools": {}, "selected": []}
    for scope, regions in REGIONS.items():
        rows = list(csv.DictReader(open(PARENT / f"{scope}_best100_samples.csv")))
        scored = []
        for i, r in enumerate(rows):
            loss = sum(float(r[f"ce_loss_independent_{c}"]) for c in regions)
            edits = {c: r[c] for c in regions}
            vh = splice(edits)
            scored.append({"row_id": i, "source": f"igdesign_{scope}_best100", "loss": loss,
                           "edits": edits, "vh": vh, "vl": REF_VL,
                           "seq_hash": hashlib.sha256((vh + "|" + REF_VL).encode()).hexdigest()[:16]})
        # CE ascending, deterministic row ID tie-break (no native/Hamming in selection)
        scored.sort(key=lambda x: (x["loss"], x["row_id"]))
        chosen, seen = [], set()
        for x in scored:
            if x["vh"] in seen:
                continue
            seen.add(x["vh"])
            chosen.append(x)
            if len(chosen) >= 6:
                break
        out["pools"][scope] = {"n_rows": len(rows), "n_unique": len({x["vh"] for x in scored}),
                               "selected": len(chosen)}
        for x in chosen:
            # native AAR computed here ONLY for reporting, not used in selection
            aar = sum(sum(a == b for a, b in zip(x["edits"][c], NATIVE[c])) / len(NATIVE[c]) for c in regions) / len(regions)
            out["selected"].append({**x, "scope": scope, "evaluator_only_aar": round(aar, 6)})
    (N / "results/armA_selection.json").write_text(json.dumps(out, indent=2))
    print("Arm A selected", len(out["selected"]), out["pools"])


if __name__ == "__main__":
    main()
