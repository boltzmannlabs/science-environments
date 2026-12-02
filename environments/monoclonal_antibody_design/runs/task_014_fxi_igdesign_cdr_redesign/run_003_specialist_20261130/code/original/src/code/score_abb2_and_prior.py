#!/usr/bin/env python3
"""Matched experimental-6HHC scoring for ABB2 panel + rescore of genuine PRIOR ABB3 models.
Same frozen protocol: 227 CA, 198 framework CA Kabsch, five regions, angstrom, native first.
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
PARENT = N.parent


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
    return np.array([e[2] for e in entries[i:i + len(seq)]]) if i >= 0 else None


def model_pair(pdb, vh, vl):
    ch = parse_ca(pdb)
    H = L = None
    for entries in ch.items() and ch.values():
        if H is None: H = extract(vh, entries)
        if L is None: L = extract(vl, entries)
    assert H is not None and L is not None and len(H) == 120 and len(L) == 107, pdb
    return H, L


def main():
    ch6 = parse_ca(RAW6)
    refH = refL = None
    cmap = {}
    for c, entries in ch6.items():
        if refH is None:
            x = extract(native["vh"], entries)
            if x is not None: refH, cmap["heavy"] = x, c
        if refL is None:
            x = extract(native["vl"], entries)
            if x is not None: refL, cmap["light"] = x, c
    assert refH is not None and refL is not None
    ref = np.vstack([refH, refL])

    def score(pdb, vh, vl):
        H, L = model_pair(pdb, vh, vl)
        mob = np.vstack([H, L])
        R, t = kabsch_fit(mob[FW], ref[FW])
        return regional((R @ mob.T).T + t, ref)

    out = {"protocol": {"predictors": ["ABB2 rank0 unrefined", "ABB3 onehot plddt-loss (prior, rescored)"],
        "reference": "EXPERIMENTAL 6HHC Fv CA", "chain_map": cmap, "atoms": "CA", "units": "angstrom",
        "fit": "single Kabsch on 198 framework CA, no regional refit", "value_class": "executed_computed",
        "predictors_never_averaged": True}, "abb2_panel": {}, "prior_abb3_rescored": {}}
    # ABB2 new panel
    for it in panel["panel"]:
        cid = it["candidate_id"]
        pdb = N / "results/raw/abb2_structures" / f"{cid}.pdb"
        assert pdb.is_file(), pdb
        out["abb2_panel"][cid] = {"row": score(pdb, it["vh"], it["vl"]), "arm": it["arm"],
                                  "sequence_hash": it["sequence_hash"]}
    # PRIOR genuine ABB3 structures rescored with new experimental protocol
    prior_panel = json.loads((PARENT / "results/panel.json").read_text())
    pm = {x["candidate_id"]: x for x in prior_panel}
    for pdb in sorted((PARENT / "results/raw/abb3_structures").glob("*.pdb")):
        cid = pdb.stem
        if cid in pm:
            out["prior_abb3_rescored"][cid] = {"row": score(pdb, pm[cid]["vh"], pm[cid]["vl"]),
                                               "arm": "PRIOR_ABB3", "sequence_hash": pm[cid]["sequence_hash"]}
    (N / "results/scrmsd_abb2_and_prior.json").write_text(json.dumps(out, indent=2))
    nb = out["abb2_panel"]["phase_native"]["row"]["fv"]
    best2 = min((v for k, v in out["abb2_panel"].items() if k != "phase_native"), key=lambda v: v["row"]["fv"])
    bestp = min(out["prior_abb3_rescored"].values(), key=lambda v: v["row"]["fv"])
    print("ABB2 native fv", nb, "best", best2["row"]["fv"])
    print("prior ABB3 rescore best fv", bestp["row"]["fv"], "n", len(out["prior_abb3_rescored"]))


if __name__ == "__main__":
    main()
