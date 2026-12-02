#!/usr/bin/env python3
"""EV.iface (+ per-record Protenix score aggregation support).

For each pool record: pick BEST POSE = max ipTM across all 15 samples (3 seeds x 5).
That pose defines the record's ipTM/pLDDT and feeds interface analysis:
  - paratope: antibody residues with CA within 10 A of antigen CA (per stage-0 recipe)
  - contacts: antigen-antibody CA-CA pairs < 6 A (count + residue sets)
  - epitope-overlap fraction vs 26-res 4ZQK mask (construct_i = uniprot_i - 24)
  - CDR-residue pLDDT: mean B-factor of antibody residues whose 1-based sequence
    index falls in CDR-H3/L3 (ANARCI Kabat regions from anarci_results.json)
  - antigen-CA RMSD per pose vs record best pose (superpose antibody CA, RMSD antigen CA;
    same Kabsch recipe as stage-0) -> max across poses = pose heterogeneity measure
  - glycan proximity: any antibody-antigen contacting CA pair where the ANTIGEN
    residue is N49/N58/N74/N116 (construct numbering; UniProt+24) within 8 A of an
    antibody CA -> flag which glycosites.
Outputs: runs/EVAL/ev_iface.csv (+ ev_protenix_poses.json raw per-pose table).
Run with protenix_fresh python (gemmi+numpy).
"""
import glob, json, os, sys
import gemmi
import numpy as np

BASE = "/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task3_subagent/task_003_pd1_framework_guided_cdr_design/run_004_diffab_igdesign_comparison"
OUT = os.path.join(BASE, "runs", "EVAL")

MASK_RES = ["F63","V64","L65","N66","Y68","S73","N74","Q75","T76","D77","K78","L79","A80","A81",
            "P83","E84","G124","I126","S127","L128","A129","P130","K131","A132","Q133","I134"]
MASK_CONSTRUCT = {int(r[1:]) - 24: r for r in MASK_RES}
GLYCAN_SITES_CONSTRUCT = [49, 58, 74, 116]  # N49/N58/N74/N116 UniProt == construct 25/34/50/92? No:
# UniProt N49 -> construct 49-24=25. Careful: dossier glycosites are UniProt numbering (N49,N58,N74,N116).
# Construct i = UniProt - 24, so construct indices are 25, 34, 50, 92. Map by residue NAME==ASN at those idx.

def is_aa(r):
    info = gemmi.find_tabulated_residue(r.name)
    return bool(info and info.is_amino_acid() and info.one_letter_code not in ("X",))

def one_letter(rn):
    info = gemmi.find_tabulated_residue(rn)
    return info.one_letter_code.upper() if info and info.one_letter_code else "X"

def chain_data(ch):
    seq, cas, bfs = "", {}, {}
    for r in ch:
        if not is_aa(r):
            continue
        seq += one_letter(r.name)
        ca = None
        for a in r:
            if a.name == "CA":
                ca = a; break
        cas[len(seq)] = np.array([ca.pos.x, ca.pos.y, ca.pos.z]) if ca else None
        bfs[len(seq)] = ca.b_iso if ca else None
    return seq, cas, bfs

def find_key(o, key):
    if isinstance(o, dict):
        for k, v in o.items():
            if k.lower() == key:
                return float(v)
            r = find_key(v, key)
            if r is not None:
                return r
    elif isinstance(o, list):
        for v in o:
            r = find_key(v, key)
            if r is not None:
                return r
    return None

def kabsch(P, Q):
    Pc, Qc = P.mean(0), Q.mean(0)
    H = (P - Pc).T @ (Q - Qc)
    V, S, W = np.linalg.svd(H)
    d = np.sign(np.linalg.det(V @ W))
    R = V @ np.diag([1.0, 1.0, d]) @ W
    return R, Qc - Pc @ R

# --- inputs
pool = json.load(open(os.path.join(OUT, "ev_eval_pool.json")))["eval_pool"]
manifest = {r["candidate_id"]: r for r in json.load(open(os.path.join(OUT, "ev_manifest.json")))["records"]}
anarci = json.load(open(os.path.join(OUT, "anarci", "anarci_results.json")))
gateseq = {}
import csv
with open(os.path.join(OUT, "ev_gateseq.csv")) as f:
    for row in csv.DictReader(f):
        gateseq[row["candidate_id"]] = row

def cdr_indices(cid, chain_key):
    """1-based sequence indices of CDR-H3 (vh) / L3 (vl) from ANARCI Kabat regions."""
    rec = anarci[cid][chain_key]
    idx = []
    for (num, ins), aa in rec["kabat_regions"]:
        if aa in ("-", None) or aa == "":
            continue
        idx.append(((num, ins), aa))
    # CDR-H3: Kabat 95..102 ; CDR-L3: Kabat 89..97 (inclusive, insertion-aware)
    lo, hi = (95, 102) if chain_key == "vh" else (89, 97)
    sel, out = [], []
    pos = 0
    for (num, ins), aa in idx:
        pos += 1
        if lo <= num <= hi:
            sel.append(((num, ins), aa)); out.append(pos)
    return out, "".join(a for _, a in sel)

rows, pose_table, failures = [], [], {}
for cid in pool:
    d = os.path.join(OUT, "protenix", cid, "prot_out")
    cifs = sorted(glob.glob(os.path.join(d, "**", "*.cif"), recursive=True))
    if not cifs:
        failures[cid] = "no output cifs"
        continue
    vh, vl = manifest[cid]["vh"], manifest[cid]["vl"]
    pose_recs = []
    for cif in cifs:
        doc = gemmi.cif.read(cif)
        st = gemmi.make_structure_from_block(doc.sole_block())
        model = st[0]
        seqs, cas, bfs = {}, {}, {}
        for ch in model:
            s, c, b = chain_data(ch)
            seqs[ch.name], cas[ch.name], bfs[ch.name] = s, c, b
        role = {}
        for name, s in seqs.items():
            if s == vh: role[name] = "H"
            elif s == vl: role[name] = "L"
        ag = [n for n, s in seqs.items() if n not in role]
        if len(role) != 2 or len(ag) != 1:
            pose_recs.append({"cif": cif, "echo": False}); continue
        aname = ag[0]
        hname = [n for n, r in role.items() if r == "H"][0]
        lname = [n for n, r in role.items() if r == "L"][0]
        stem = os.path.basename(cif)[:-4]
        sample_id = stem.split("_sample_")[-1]
        seed = os.path.basename(os.path.dirname(os.path.dirname(cif))).replace("seed_", "")
        iptm = None; plddt = None
        for cj in sorted(glob.glob(os.path.join(os.path.dirname(cif), "*confidence*sample_%s.json" % sample_id))):
            try:
                j = json.load(open(cj))
            except Exception:
                continue
            iptm = iptm if iptm is not None else find_key(j, "iptm")
            plddt = plddt if plddt is not None else find_key(j, "plddt")
        pose_recs.append({"cif": cif, "echo": True, "seed": seed, "sample": int(sample_id),
                          "iptm": iptm, "plddt": plddt,
                          "_h": hname, "_l": lname, "_a": aname, "_cas": cas, "_bfs": bfs,
                          "_seqs": seqs})
    good = [p for p in pose_recs if p.get("echo")]
    if not good:
        failures[cid] = "no pose passed echo"
        continue
    best = max(good, key=lambda p: (p["iptm"] if p["iptm"] is not None else -1))

    # antigen-CA RMSD of every pose vs best (superpose antibody CA)
    ref_ab = np.array([q for ch in (best["_h"], best["_l"]) for q in best["_cas"][ch].values() if q is not None])
    ag_ref = np.array([q for q in best["_cas"][best["_a"]].values() if q is not None])
    for p in good:
        try:
            ab = np.array([q for ch in (p["_h"], p["_l"]) for q in p["_cas"][ch].values() if q is not None])
            n = min(len(ref_ab), len(ab))
            R, t = kabsch(ab[:n], ref_ab[:n])
            ag = np.array([q for q in p["_cas"][p["_a"]].values() if q is not None])
            m = min(len(ag), len(ag_ref))
            moved = ag[:m] @ R + t
            p["ag_rmsd_vs_best"] = round(float(np.sqrt(((moved - ag_ref[:m]) ** 2).sum(1).mean())), 3)
        except Exception:
            p["ag_rmsd_vs_best"] = None

    # interface on best pose
    ab_ca_h = best["_cas"][best["_h"]]
    ab_ca_l = best["_cas"][best["_l"]]
    ag_ca = best["_cas"][best["_a"]]
    ab_all = np.array([q for q in list(ab_ca_h.values()) + list(ab_ca_l.values()) if q is not None])
    paratope_h, paratope_l, contacts6 = [], [], 0
    epitope_idx = set()
    glycan_close = set()
    ab_ca_named = [(ch, i, q) for ch in (best["_h"], best["_l"]) for i, q in best["_cas"][ch].items() if q is not None]
    ab_arr = np.array([q for _, _, q in ab_ca_named])
    for i, p in ag_ca.items():
        if p is None: continue
        dmin = float(np.sqrt(((ab_arr - p) ** 2).sum(1).min()))
        if dmin <= 10.0:
            epitope_idx.add(i)
        if dmin < 6.0:
            contacts6 += 1
        if i in (25, 34, 50, 92):  # glycosite construct idx (UniProt N49/N58/N74/N116 - 24)
            if dmin <= 8.0:
                glycan_close.add("N" + str(i + 24))
    for i, q in ab_ca_h.items():
        if q is None: continue
        dmin = min(np.sqrt(((np.array([p for p in ag_ca.values() if p is not None]) - q) ** 2).sum(1)))
        if dmin <= 10.0: paratope_h.append(i)
    for i, q in ab_ca_l.items():
        if q is None: continue
        dmin = min(np.sqrt(((np.array([p for p in ag_ca.values() if p is not None]) - q) ** 2).sum(1)))
        if dmin <= 10.0: paratope_l.append(i)

    overlap = len(epitope_idx & set(MASK_CONSTRUCT))
    # CDR pLDDT from B-factors of best pose
    h3_idx, h3_seq_rec = cdr_indices(cid, "vh")
    l3_idx, l3_seq_rec = cdr_indices(cid, "vl")
    hb = [best["_bfs"][best["_h"]][i] for i in h3_idx if best["_bfs"][best["_h"]].get(i) is not None]
    lb = [best["_bfs"][best["_l"]][i] for i in l3_idx if best["_bfs"][best["_l"]].get(i) is not None]
    cdr_plddt = float(np.mean(hb + lb)) if (hb or lb) else None
    h3_in_paratope = len(set(h3_idx) & set(paratope_h))
    l3_in_paratope = len(set(l3_idx) & set(paratope_l))

    seed_best = {}
    for p in good:
        s = p["seed"]
        if p["iptm"] is not None and (s not in seed_best or p["iptm"] > seed_best[s]):
            seed_best[s] = p["iptm"]

    row = {
        "candidate_id": cid,
        "label": manifest[cid]["label"],
        "workflow": manifest[cid]["workflow"],
        "best_iptm": round(best["iptm"], 4) if best["iptm"] is not None else None,
        "best_plddt": round(best["plddt"], 2) if best["plddt"] is not None else None,
        "best_pose": os.path.relpath(best["cif"], OUT),
        "best_seed": best["seed"], "best_sample": best["sample"],
        "n_poses": len(good),
        "iptm_per_seed_best": json.dumps({k: round(v, 4) for k, v in sorted(seed_best.items())}),
        "cdr_h3l3_plddt": round(cdr_plddt, 2) if cdr_plddt is not None else None,
        "ag_rmsd_max_vs_best": max((p["ag_rmsd_vs_best"] or 0) for p in good),
        "ag_rmsd_mean_vs_best": round(float(np.mean([p["ag_rmsd_vs_best"] or 0 for p in good])), 3),
        "paratope_n": len(paratope_h) + len(paratope_l),
        "paratope_h_n": len(paratope_h), "paratope_l_n": len(paratope_l),
        "h3_in_paratope": h3_in_paratope, "l3_in_paratope": l3_in_paratope,
        "contacts_ca_lt6_pairs": contacts6,
        "epitope_overlap_n": overlap, "epitope_overlap_fraction": round(overlap / 26, 4),
        "glycan_proximal_sites": ";".join(sorted(glycan_close)) or "none",
    }
    rows.append(row)
    pose_table.append({"candidate_id": cid,
                       "poses": [{k: v for k, v in p.items() if not k.startswith("_")} for p in good]})

json.dump({"pose_table": pose_table, "failures": failures},
          open(os.path.join(OUT, "ev_protenix_poses.json"), "w"), indent=1)

if rows:
    keys = list(rows[0].keys())
    with open(os.path.join(OUT, "ev_iface.csv"), "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=keys)
        w.writeheader(); w.writerows(rows)
print(f"records={len(rows)} failures={len(failures)}")
if failures:
    print("failed:", json.dumps(failures))
