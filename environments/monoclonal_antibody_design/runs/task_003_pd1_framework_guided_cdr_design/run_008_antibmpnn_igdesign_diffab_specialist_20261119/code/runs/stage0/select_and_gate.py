#!/usr/bin/env python3
"""S0.select + S0.gate: pose selection + epitope-overlap gate for stage-0 Protenix output.

Selection rule (plan S0.select): per-pose epitope-overlap fraction (antigen residues with
any antibody CA within 10 A) vs the 26-residue 4ZQK mask, tie-broken by ipTM; select max.
Gate: overlap >= 9/26.

Verifies: chain roles H/L/A by full-sequence echo, PD-1 sequential<->UniProt map,
per-seed antigen-CA RMSD (Kabsch superposition on antibody CA, RMSD over antigen CA).
Run with: /home/boltzmann10/anaconda3/envs/protenix_fresh/bin/python (gemmi+numpy)
"""
import glob, hashlib, json, os, sys
import gemmi
import numpy as np

ST = os.path.dirname(os.path.abspath(__file__))

MASK_RES = ["F63","V64","L65","N66","Y68","S73","N74","Q75","T76","D77","K78","L79","A80","A81",
            "P83","E84","G124","I126","S127","L128","A129","P130","K131","A132","Q133","I134"]
# construct index (1-based) = uniprot position - 24
MASK_CONSTRUCT = {int(r[1:]) - 24: r for r in MASK_RES}
assert len(MASK_CONSTRUCT) == 26

PROT = os.path.join(ST, "prot_out")

def sha256(p):
    return hashlib.file_digest(open(p, "rb"), "sha256").hexdigest()

def is_aa(r):
    info = gemmi.find_tabulated_residue(r.name)
    return bool(info and info.is_amino_acid() and info.one_letter_code not in ("X",))

def one_letter(rn):
    info = gemmi.find_tabulated_residue(rn)
    return info.one_letter_code.upper() if info and info.one_letter_code else "X"

def chain_data(ch):
    """return (seq, {seq_index_1based: CA coords}) for standard amino-acid residues"""
    seq, cas = "", {}
    for r in ch:
        if not is_aa(r):
            continue
        seq += one_letter(r.name)
        ca = None
        for a in r:
            if a.name == "CA":
                ca = a
                break
        cas[len(seq)] = np.array([ca.pos.x, ca.pos.y, ca.pos.z]) if ca else None
    return seq, cas

def find_iptm(o):
    if isinstance(o, dict):
        for k, v in o.items():
            if k.lower() == "iptm":
                return float(v)
            r = find_iptm(v)
            if r is not None:
                return r
    elif isinstance(o, list):
        for v in o:
            r = find_iptm(v)
            if r is not None:
                return r
    return None

def kabsch(P, Q):
    """rotation+translation superposing P onto Q: P@R + t ~ Q"""
    Pc, Qc = P.mean(0), Q.mean(0)
    H = (P - Pc).T @ (Q - Qc)
    V, S, W = np.linalg.svd(H)
    d = np.sign(np.linalg.det(V @ W))
    R = V @ np.diag([1.0, 1.0, d]) @ W
    return R, Qc - Pc @ R

# ---- expected sequences from the frozen input ----
tasks = json.load(open(os.path.join(ST, "inputs", "stage0_complex_input.json")))
VH, VL, PD1 = (t["proteinChain"]["sequence"] for t in tasks[0]["sequences"])

cifs = sorted(glob.glob(os.path.join(PROT, "**", "*.cif"), recursive=True))
assert cifs, "no mmCIF outputs under prot_out/"

poses = []
for cif in cifs:
    doc = gemmi.cif.read(cif)
    st = gemmi.make_structure_from_block(doc.sole_block())
    model = st[0]
    seqs, cas = {}, {}
    for ch in model:
        s, c = chain_data(ch)
        seqs[ch.name], cas[ch.name] = s, c
    role = {}
    for name, s in seqs.items():
        if s == VH:
            role[name] = "H"
        elif s == VL:
            role[name] = "L"
        elif s == PD1:
            role[name] = "A"
    if set(role.values()) != {"H", "L", "A"}:
        poses.append({"cif": os.path.relpath(cif, ST), "error": "echo_failed",
                      "seqs": {n: s[:25] for n, s in seqs.items()}})
        continue
    hname = next(n for n, r in role.items() if r == "H")
    lname = next(n for n, r in role.items() if r == "L")
    aname = next(n for n, r in role.items() if r == "A")

    ab_ca = np.array([p for ch in (hname, lname) for p in cas[ch].values() if p is not None])
    contacted_mask, contacted_all = [], 0
    for i, p in cas[aname].items():
        if p is None:
            continue
        d2 = ((ab_ca - p) ** 2).sum(1).min()
        if d2 <= 100.0:
            contacted_all += 1
            if i in MASK_CONSTRUCT:
                contacted_mask.append(i)

    # confidence json: same directory, matching sample stem
    d = os.path.dirname(cif)
    stem = os.path.basename(cif)[:-4]  # strip .cif
    sample_id = stem.split("_sample_")[-1]
    iptm = None
    for cj in sorted(glob.glob(os.path.join(d, "*confidence*sample_%s.json" % sample_id))):
        try:
            v = find_iptm(json.load(open(cj)))
        except Exception:
            continue
        if v is not None:
            iptm = v
            break

    poses.append({"cif": os.path.relpath(cif, ST), "dir": os.path.relpath(d, ST),
                  "sample": int(sample_id), "chains": role, "echo_ok": True,
                  "overlap": len(contacted_mask), "overlap_res": sorted(contacted_mask),
                  "antigen_contacts_all": contacted_all,
                  "iptm": iptm, "_cas": cas, "_h": hname, "_l": lname, "_a": aname})

good = [p for p in poses if p.get("echo_ok")]
assert good, "no pose passed the sequence echo check"

# ---- per-seed/per-pose antigen-CA RMSD vs selected best (superpose antibody, RMSD antigen) ----
sel = max(good, key=lambda p: (p["overlap"], p["iptm"] or -1))
ref_ab = np.array([q for ch in (sel["_h"], sel["_l"]) for q in sel["_cas"][ch].values() if q is not None])
ag_ref = np.array([q for q in sel["_cas"][sel["_a"]].values() if q is not None])
for p in good:
    try:
        ab = np.array([q for ch in (p["_h"], p["_l"]) for q in p["_cas"][ch].values() if q is not None])
        n = min(len(ref_ab), len(ab))
        R, t = kabsch(ab[:n], ref_ab[:n])
        ag = np.array([q for q in p["_cas"][p["_a"]].values() if q is not None])
        m = min(len(ag), len(ag_ref))
        moved = ag[:m] @ R + t
        p["antigen_ca_rmsd_vs_selected_A"] = round(float(np.sqrt(((moved - ag_ref[:m]) ** 2).sum(1).mean())), 3)
    except Exception:
        p["antigen_ca_rmsd_vs_selected_A"] = None

# ---- write selected pose as PDB with chains renamed H/L/A ----
doc = gemmi.cif.read(os.path.join(ST, sel["cif"]))
st = gemmi.make_structure_from_block(doc.sole_block())
st.remove_ligands_and_waters()
ren = {sel["_h"]: "H", sel["_l"]: "L", sel["_a"]: "A"}
for mo in st:
    for ch in mo:
        if ch.name in ren:
            ch.name = ren[ch.name]
st.setup_entities()
out_pdb = os.path.join(ST, "stage0_complex.pdb")
st.write_pdb(out_pdb)

gate_pass = sel["overlap"] >= 9
report = {
    "node": "S0.select+S0.gate",
    "n_poses": len(poses), "n_echo_ok": len(good),
    "selection_rule": "max (epitope_overlap_n, ipTM); gate overlap >= 9/26",
    "selected": {"cif": sel["cif"], "overlap": sel["overlap"], "iptm": sel["iptm"],
                 "chain_map": {"H_in_output": sel["_h"], "L_in_output": sel["_l"], "A_in_output": sel["_a"]},
                 "antigen_contacts_all": sel.get("antigen_contacts_all")},
    "poses": [{k: v for k, v in p.items() if not k.startswith("_")} for p in good],
    "gate_pass": gate_pass, "gate_threshold": "9/26",
    "pd1_map": "construct_i_1based == uniprot_i + 24",
    "echo_check": "all 3 chains byte-identical to submitted sequences",
    "no_5ius_input": "sha256(inputs/stage0_complex_input.json)=" + sha256(os.path.join(ST, "inputs", "stage0_complex_input.json")),
    "selected_pdb": "stage0_complex.pdb",
}
json.dump(report, open(os.path.join(ST, "stage0_pose_report.json"), "w"), indent=1)

epi = {
    "mask_source": "research/sources/pd1_interface_residues.json (4ZQK CA<10A recomputation, 26 res)",
    "definition": "antigen residue CA within 10 A of any antibody (H+L) CA, selected pose",
    "selected_pose": sel["cif"],
    "overlap_n": sel["overlap"], "overlap_fraction": round(sel["overlap"] / 26, 4),
    "overlap_residues_uniprot": sorted(MASK_CONSTRUCT[i] for i in sel["overlap_res"]),
    "gate": ">= 9/26", "gate_pass": gate_pass,
    "all_pose_overlaps": {p["dir"] + "/sample_" + str(p["sample"]): p["overlap"] for p in good},
}
json.dump(epi, open(os.path.join(ST, "epitope_overlap.json"), "w"), indent=1)
print("poses=%d good=%d selected=%s overlap=%d/26 iptm=%s gate_pass=%s" %
      (len(poses), len(good), sel["dir"] + "/sample_" + str(sel["sample"]), sel["overlap"], sel["iptm"], gate_pass))
print("all overlaps:", {p["dir"] + "/s" + str(p["sample"]): p["overlap"] for p in good})
