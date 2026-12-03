#!/usr/bin/env python3
"""W1.2 analysis: per-candidate Boltz-2 confidence + epitope contacts + H-bonds + clashes.

Outputs: evaluation/screening_results.json + evaluation/screening_summary.csv

Metric definitions (frozen for this node):
  - iptm, complex_plddt: from confidence_<cid>_model_0.json
  - ab_iptm / ac_iptm: pair_chains_iptm["0"]["1"] (A-B) and ["0"]["2"] (A-C);
    chain indices 0/1/2 = A/B/C per processed manifest chain order (A first).
  - epitope contacts: any antibody (B or C) heavy atom within 5.0 A of any atom
    of chain-A hotspot residue (37/39/41/96/98); constraint residue 40 reported
    separately, not counted in the 0-5 score.
  - CDR attribution: contacting antibody residue -> scFv position via
    B local resnum 1-120 = scFv 1-120 (VH); C local resnum 1-107 = scFv
    136-242 (VL); CDR masks VH 26-33/51-58/97-109, VL 27-32/50-55/89-97
    (scFv-position space).
  - H-bonds: donor-acceptor N/O pairs <= 3.5 A across A-(B/C) interface.
    CRUDE geometric criterion only (no angle/chemistry filtering) - labeled.
  - clashes: nonbonded heavy-atom pairs < 2.4 A across the interface
    (same-bond/backbone-bond proximity NOT excluded - crude, labeled).
"""
import csv, glob, json, math, os
from collections import defaultdict

BASE = "/home/boltzmann10/MONOCLONAL_SUBAGENT/task_002_pdl1_epitope_targeted_scfv_design"
OUT = f"{BASE}/evaluation/boltz2"
HOTSPOTS = [37, 39, 41, 96, 98]
CONSTRAINT_RES = 40
CONTACT_D = 5.0
HBOND_D = 3.5
CLASH_D = 2.4
VH_CDR = [(26, 33), (51, 58), (97, 109)]
VL_CDR = [(27, 32), (50, 55), (89, 97)]   # scFv-position space (136-242)

def load_pdb(path):
    """Return list of (chain, resnum_int, resname, atom, x, y, z, element)."""
    atoms = []
    for line in open(path):
        if not (line.startswith("ATOM") or line.startswith("HETATM")):
            continue
        atom = line[12:16].strip()
        alt = line[16]
        if alt not in (" ", "A"):
            continue
        try:
            resnum = int(line[22:26])
        except ValueError:
            continue
        element = line[76:78].strip() or atom[0]
        atoms.append((line[21], resnum, line[17:20].strip(), atom,
                      float(line[30:38]), float(line[38:46]), float(line[46:54]), element))
    return atoms

def cdr_label(chain, resnum):
    if chain == "B":
        for j, (a, b) in enumerate(VH_CDR, 1):
            if a <= resnum <= b:
                return f"H{j}"
        return None
    if chain == "C":
        scfv = 135 + resnum           # C local 1-107 -> scFv 136-242
        for j, (a, b) in enumerate(VL_CDR, 1):
            if a <= scfv <= b:
                return f"L{j}"
        return None
    return None

def analyze(cid):
    cdir = f"{OUT}/{cid}"
    confs = glob.glob(f"{cdir}/**/confidence_{cid}_model_0.json", recursive=True)
    pdbs = glob.glob(f"{cdir}/**/{cid}_model_0.pdb", recursive=True)
    assert confs and pdbs, f"{cid}: missing outputs"
    conf = json.load(open(confs[0]))
    atoms = load_pdb(pdbs[0])

    chains = defaultdict(list)
    for at in atoms:
        chains[at[0]].append(at)
    assert set(chains) >= {"A", "B", "C"}, f"{cid}: chains {sorted(chains)}"

    # --- epitope contacts (any atom within 5.0 A of hotspot atoms) ---
    hot_atoms = [a for a in chains["A"] if a[1] in HOTSPOTS or a[1] == CONSTRAINT_RES]
    ab_atoms = chains["B"] + chains["C"]
    contacted, cdr_residues = set(), defaultdict(set)
    constraint_contacted = False
    for ha in hot_atoms:
        for ab in ab_atoms:
            d = math.dist(ha[4:7], ab[4:7])
            if d <= CONTACT_D:
                if ha[1] == CONSTRAINT_RES:
                    constraint_contacted = True
                    continue
                contacted.add(ha[1])
                lab = cdr_label(ab[0], ab[1])
                if lab:
                    cdr_residues[lab].add((ab[0], ab[1]))
    # --- H-bonds + clashes across interface (heavy atoms, N/O for hbond) ---
    hbonds, clashes = 0, 0
    for ta in chains["A"]:
        for ab in ab_atoms:
            if ta[7] == "H" or ab[7] == "H":     # heavy atoms only
                continue
            d = math.dist(ta[4:7], ab[4:7])
            if d <= CLASH_D:
                clashes += 1
            if (d <= HBOND_D and {ta[7], ab[7]} <= {"N", "O"}):
                hbonds += 1
    return {
        "candidate_id": cid,
        "iptm": round(conf["iptm"], 4),
        "complex_plddt": round(conf["complex_plddt"], 4),
        "ab_iptm": round(conf["pair_chains_iptm"]["0"]["1"], 4),
        "ac_iptm": round(conf["pair_chains_iptm"]["0"]["2"], 4),
        "ptm": round(conf["ptm"], 4),
        "hotspots_contacted": sorted(contacted),
        "n_hotspots_contacted": len(contacted),
        "constraint_40_contacted": constraint_contacted,
        "cdr_contributions": {k: sorted(v) for k, v in sorted(cdr_residues.items())},
        "n_cdr_residues": sum(len(v) for v in cdr_residues.values()),
        "interface_hbonds_crude": hbonds,
        "interface_clashes_lt2p4": clashes,
        "confidence_json": confs[0],
        "predicted_pdb": pdbs[0],
    }

def main():
    manifest = json.load(open(f"{OUT}/input_manifest.json"))
    status = {r["candidate_id"]: r for r in json.load(open(f"{OUT}/run_status.json"))["results"]}
    rows, skipped = [], []
    for c in manifest["candidates"]:
        cid = c["candidate_id"]
        if status.get(cid, {}).get("ok"):
            rows.append({**{"antibmpnn_score": c["antibmpnn_score"]}, **analyze(cid)})
        else:
            skipped.append({"candidate_id": cid, "status": status.get(cid, {}).get("status", "not_run")})
    rows.sort(key=lambda r: -r["iptm"])
    results = {
        "node": "W1.2 bounded local Boltz-2 screening",
        "target": json.load(open(f"{OUT}/input_manifest.json"))["target"],
        "metric_definitions": {
            "epitope_contact": f"any antibody atom <= {CONTACT_D} A of hotspot residue atom (A-chain numbering {HOTSPOTS})",
            "hbonds": f"CRUDE geometric: N/O donor-acceptor pairs <= {HBOND_D} A across A-(B|C); no angle filter",
            "clashes": f"CRUDE: heavy-atom pairs < {CLASH_D} A across interface; bonded neighbors not excluded",
            "cdr_masks": {"VH": "26-33/51-58/97-109", "VL": "27-32/50-55/89-97 (scFv 136-242 space)"}},
        "results": rows, "skipped": skipped}
    with open(f"{BASE}/evaluation/screening_results.json", "w") as f:
        json.dump(results, f, indent=2)
    with open(f"{BASE}/evaluation/screening_summary.csv", "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["candidate_id", "antibmpnn_score", "iptm", "complex_plddt", "ab_iptm",
                    "ac_iptm", "n_hotspots_contacted", "hotspots", "n_cdr_residues",
                    "cdrs", "hbonds_crude", "clashes_lt2p4"])
        for r in rows:
            w.writerow([r["candidate_id"], r["antibmpnn_score"], r["iptm"], r["complex_plddt"],
                        r["ab_iptm"], r["ac_iptm"], r["n_hotspots_contacted"],
                        "/".join(map(str, r["hotspots_contacted"])), r["n_cdr_residues"],
                        "+".join(r["cdr_contributions"].keys()), r["interface_hbonds_crude"],
                        r["interface_clashes_lt2p4"]])
    print(f"analyzed {len(rows)}, skipped {len(skipped)}")
    for r in rows:
        print(r["candidate_id"], "iptm", r["iptm"], "cplddt", r["complex_plddt"],
              "hot", r["n_hotspots_contacted"], "hb", r["interface_hbonds_crude"],
              "clash", r["interface_clashes_lt2p4"])

if __name__ == "__main__":
    main()
