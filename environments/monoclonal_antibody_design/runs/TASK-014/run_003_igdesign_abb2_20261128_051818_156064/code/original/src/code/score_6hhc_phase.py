#!/usr/bin/env python3
"""PH_SCORE: matched experimental-6HHC CA scoring of new-phase ABB3 models.

Reference = experimental 6HHC Fv CA (NOT a predicted native, NOT self-zero).
Chain roles by sequence identity + length (VH120/VL107). Single Kabsch on
198 framework CA (VH non-CDR + all VL), no regional refit. Regions separate.
Native-first controls: identity self=0; rigid transform ~0; known perturbation
|d|/sqrt(N). Writes results/scrmsd_6hhc_phase.json.
"""
import json, sys
from pathlib import Path
import numpy as np

N = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(N / "src/code"))
from control_checks import CDR, CDR_IDX, FW, kabsch_fit, rmsd, regional, THREE

RAW6 = N / "src/inputs/rcsb_6hhc_raw.pdb"
panel = json.loads((N / "results/panel_phase.json").read_text())
native = panel["panel"][0]


def parse_ca(path):
    ch = {}
    for line in Path(path).read_text().splitlines():
        if line.startswith("ATOM") and line[12:16].strip() == "CA":
            c = line[21]
            ch.setdefault(c, []).append((line[22:27], THREE.get(line[17:20].strip(), "X"),
                                         np.array([float(line[30:38]), float(line[38:46]), float(line[46:54])])))
    return ch


def extract(seq, entries):
    s = "".join(e[1] for e in entries)
    i = s.find(seq)
    if i < 0:
        return None
    return np.array([e[2] for e in entries[i:i + len(seq)]])


def model_pair(pdb, vh, vl):
    ch = parse_ca(pdb)
    H = L = None
    for entries in ch.values():
        if H is None:
            H = extract(vh, entries)
        if L is None:
            L = extract(vl, entries)
    assert H is not None and L is not None and len(H) == 120 and len(L) == 107, pdb
    return H, L


def main():
    ch6 = parse_ca(RAW6)
    refH = refL = None
    chain_map = {}
    for c, entries in ch6.items():
        if refH is None:
            x = extract(native["vh"], entries)
            if x is not None:
                refH, chain_map["heavy"] = x, c
        if refL is None:
            x = extract(native["vl"], entries)
            if x is not None:
                refL, chain_map["light"] = x, c
    assert refH is not None and refL is not None, chain_map
    ref = np.vstack([refH, refL])
    # native controls from calculator (already frozen)
    ctrl = json.loads((N / "src/results/control_checks.json").read_text())
    out = {"protocol": {"predictor": "ABB3 onehot plddt-loss single model",
                        "reference": "EXPERIMENTAL 6HHC Fv CA (rcsb_6hhc_raw.pdb)", "chain_map": chain_map,
                        "atoms": "CA", "units": "angstrom", "fit": "single Kabsch on 198 framework CA, no regional refit",
                        "regions": list(CDR) + ["hcdr123", "fv"],
                        "value_class": "executed_computed", "label": "ABB3-local vs EXPERIMENTAL 6HHC",
                        "not_improvement_oracle": "native self-zero under predicted reference (legacy) is NOT used here"},
           "controls": ctrl["tests"], "tolerances": ctrl["tolerances_frozen"], "candidates": {}}
    # native model identity check vs experimental reference under same pipeline
    nH, nL = model_pair(N / "results/raw/abb3_structures/phase_native.pdb", native["vh"], native["vl"])
    nmob = np.vstack([nH, nL])
    R, t = kabsch_fit(nmob[FW], ref[FW])
    nfit = (R @ nmob.T).T + t
    out["native_model_vs_experimental"] = regional(nfit, ref)
    for item in panel["panel"]:
        cid = item["candidate_id"]
        H, L = model_pair(N / "results/raw/abb3_structures" / f"{cid}.pdb", item["vh"], item["vl"])
        mob = np.vstack([H, L])
        R2, t2 = kabsch_fit(mob[FW], ref[FW])
        fit = (R2 @ mob.T).T + t2
        out["candidates"][cid] = {"row": regional(fit, ref), "arm": item["arm"], "scope": item["scope"],
                                  "selection_basis": item["selection_basis"],
                                  "n_substitutions": item["n_substitutions"],
                                  "sequence_hash": item["sequence_hash"]}
    (N / "results/scrmsd_6hhc_phase.json").write_text(json.dumps(out, indent=2))
    native_fv = out["candidates"]["phase_native"]["row"]["fv"]
    print("native model Fv vs experimental 6HHC:", native_fv)
    for cid, v in sorted(out["candidates"].items(), key=lambda kv: kv[1]["row"]["fv"])[:8]:
        print(cid, v["arm"], "fv", v["row"]["fv"], "hcdr3", v["row"]["hcdr3"])


if __name__ == "__main__":
    main()
