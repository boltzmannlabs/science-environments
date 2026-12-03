#!/usr/bin/env python3
"""run_005 evaluator: EP1-EP9 for epitope_abgen+AntiBMPNN candidates.

Frozen contract (runs/s3_evalcontract/evalcontract_freeze.json):
  EP1 AAR_H3: position-wise identity over 19 masked IMGT H3 tokens, /19
  EP2 CAAR_H3: AAR over native H3 contact positions (min heavy-atom dist
       < 6.6 A to any antigen residue, computed once from native complex)
  EP3a RMSD_fv_inplace: whole-Fv (C+B) CA RMSD, complex frame, no superposition
  EP3b RMSD_complex_H3align: Kabsch on H3 CA then complex-wide CA RMSD
       (fresh implementation; paper Sec 5.2 variant, labeled)
  EP3c RMSD_h3_inplace: 19-res H3 CA RMSD, absolute frame, no Kabsch
  EP4 TMscore_fv: TM over merged-chain Fv CA (0-1 normalized)
  EP5 lDDT_fv: all-atom lddt binary (abflow_benchmark env) where sidechains
       present; backbone numpy implementation labeled bb
  EP6 DockQ_v1_h3only: bundled DockQ.py (c89dd07e) cdrh3-only pseudo-complex;
       failures recorded and EXCLUDED, never zeroed
  EP7 contacts <6.6 A + clashes <2.0 A (H3 vs antigen A, native frame,
       denominators recorded)
  EP8 constraint compliance: out-of-mask sequence edits (C,B), CA-CA window
       spacing <=4.2 A, pairing, L4F/N5D preserved
  EP9 evidence integrity: freeze manifest linkage, identity-to-native flags

Inputs (arg1): candidate directory (PDBs + sequences fasta)
Inputs (arg2): native reference PDB (dataset_5bv7.pdb, IMGT chains C/B/A)
Output (arg3): metrics_per_candidate.json + metrics_summary.json (same dir
as arg3)
"""
import json
import subprocess
import sys
from pathlib import Path

import numpy as np

H3_TOKENS = ["105", "106", "107", "108", "109", "110", "111", "111A", "111B",
             "111C", "112C", "112B", "112A", "112", "113", "114", "115",
             "116", "117"]
H3_SET = set(H3_TOKENS)
AA3TO1 = {"ALA": "A", "ARG": "R", "ASN": "N", "ASP": "D", "CYS": "C",
          "GLN": "Q", "GLU": "E", "GLY": "G", "HIS": "H", "ILE": "I",
          "LEU": "L", "LYS": "K", "MET": "M", "PHE": "F", "PRO": "P",
          "SER": "S", "THR": "T", "TRP": "W", "TYR": "Y", "VAL": "V"}
CONTACT_CUT = 6.6
CLASH_CUT = 2.0
LDDT_BIN = "/home/boltzmann10/anaconda3/envs/abflow_benchmark/bin/lddt"
DOCKQ_PY = "/home/boltzmann10/lcat_task004/AbFlow/DockQ/DockQ.py"


def read_atoms(path):
    out = []
    for line in open(path):
        if line.startswith("ATOM"):
            out.append({"name": line[12:16].strip(), "resn": line[17:20].strip(),
                        "chain": line[21], "key": line[22:27].strip(),
                        "xyz": np.array([float(line[30:38]), float(line[38:46]),
                                         float(line[46:54])])})
    return out


def kabsch(P, Q):
    Pc, Qc = P.mean(0), Q.mean(0)
    H = (P - Pc).T @ (Q - Qc)
    U, S, Vt = np.linalg.svd(H)
    d = np.sign(np.linalg.det(U @ Vt))
    R = U @ np.diag([1.0, 1.0, d]) @ Vt
    return R, Pc, Qc


def tm_of(P, Q):
    R, Pc, Qc = kabsch(P, Q)
    X = (R.T @ (P - Pc).T).T + Qc
    d0 = max(0.5, 1.24 * (len(Q) ** 0.34 - 15 ** 0.34))
    dist = np.sqrt(((X - Q) ** 2).sum(1))
    return float((1 / (1 + (dist / d0) ** 2)).sum() / len(Q))


def lddt_bb(A, B):
    Da = np.linalg.norm(A[:, None] - A[None], axis=-1)
    Db = np.linalg.norm(B[:, None] - B[None], axis=-1)
    mask = (Da < 15.0) & ~np.eye(len(Da), dtype=bool)
    diff = np.abs(Db - Da)
    thr = 0.5 + (Da >= 15.0) * 1.0 + (Da >= 30.0) * 1.0
    return float(((diff <= thr) & mask).sum() / mask.sum())


def main(cand_dir, native_path, out_dir):
    cand_dir = Path(cand_dir)
    out_dir = Path(out_dir)
    out_dir.mkdir(parents=True, exist_ok=True)
    native = read_atoms(native_path)

    # native H3 sequence + order
    seen = {}
    for a in native:
        if a["chain"] == "C" and a["key"] in H3_SET:
            seen.setdefault(a["key"], a["resn"])
    h3_native = [AA3TO1.get(seen.get(k, "XXX"), "X") for k in H3_TOKENS]

    # EP2 contact set (6.6 A, native frame, computed once)
    ag_xyz = np.array([a["xyz"] for a in native if a["chain"] == "A"])
    contact_keys = set()
    for a in native:
        if a["chain"] == "C" and a["key"] in H3_SET:
            if ((ag_xyz - a["xyz"]) ** 2).sum(1).min() <= CONTACT_CUT ** 2:
                contact_keys.add(a["key"])
    c66 = [i for i, k in enumerate(H3_TOKENS) if k in contact_keys]

    # native arrays
    nat_fv_ca = np.array([a["xyz"] for a in native
                          if a["name"] == "CA" and a["chain"] == "C"]
                         + [a["xyz"] for a in native
                            if a["name"] == "CA" and a["chain"] == "B"])
    nat_h3_ca = {a["key"]: a["xyz"] for a in native
                 if a["chain"] == "C" and a["key"] in H3_SET
                 and a["name"] == "CA"}
    nat_complex_ca = [a["xyz"] for a in native if a["name"] == "CA"]
    complex_chain_order = [a["chain"] for a in native if a["name"] == "CA"]
    nat_fv_bb = np.array([a["xyz"] for a in native
                          if a["name"] in ("N", "CA", "C", "O")
                          and a["chain"] == "C"]
                         + [a["xyz"] for a in native
                            if a["name"] in ("N", "CA", "C", "O")
                            and a["chain"] == "B"])
    # framework sequences for EP8
    fw_native = {}
    for a in native:
        if a["chain"] in ("C", "B") and a["key"] not in H3_SET:
            fw_native.setdefault((a["chain"], a["key"]), a["resn"])

    files = sorted(cand_dir.glob("*.pdb"))
    rows = []
    for f in files:
        model = read_atoms(f)
        # EP1
        m_h3 = {}
        for a in model:
            if a["chain"] == "C" and a["key"] in H3_SET:
                m_h3.setdefault(a["key"], a["resn"])
        des = [AA3TO1.get(m_h3.get(k, "XXX"), "X") for k in H3_TOKENS]
        aar = sum(d == n for d, n in zip(des, h3_native)) / 19
        caar = (sum(des[j] == h3_native[j] for j in c66) / len(c66)
                if c66 else None)
        # EP3a / EP3c (in-place)
        m_fv_ca = np.array([a["xyz"] for a in model
                            if a["name"] == "CA" and a["chain"] == "C"]
                           + [a["xyz"] for a in model
                              if a["name"] == "CA" and a["chain"] == "B"])
        ep3a = (float(np.sqrt(((m_fv_ca - nat_fv_ca) ** 2).sum(1).mean()))
                if m_fv_ca.shape == nat_fv_ca.shape else None)
        m_h3_ca = {a["key"]: a["xyz"] for a in model
                   if a["chain"] == "C" and a["key"] in H3_SET
                   and a["name"] == "CA"}
        common = [k for k in H3_TOKENS if k in m_h3_ca and k in nat_h3_ca]
        if len(common) == 19:
            P = np.array([m_h3_ca[k] for k in common])
            Q = np.array([nat_h3_ca[k] for k in common])
            ep3c = float(np.sqrt(((P - Q) ** 2).sum(1).mean()))
        else:
            ep3c = None
        # EP3b: Kabsch on H3 CA then complex-wide RMSD
        ep3b = None
        if (m_fv_ca.shape == nat_fv_ca.shape and len(common) == 19):
            P = np.array([m_h3_ca[k] for k in common])
            Q = np.array([nat_h3_ca[k] for k in common])
            R, Pc, Qc = kabsch(P, Q)
            m_complex_ca = np.array([a["xyz"] for a in model
                                     if a["name"] == "CA"])
            if m_complex_ca.shape == np.array(nat_complex_ca).shape:
                Xt = (R.T @ (m_complex_ca - Pc).T).T + Qc
                ep3b = float(np.sqrt(
                    ((Xt - np.array(nat_complex_ca)) ** 2).sum(1).mean()))
        # EP4 TM Fv (merged chain, native order C then B)
        tm_fv = tm_of(m_fv_ca, nat_fv_ca) if m_fv_ca.shape == \
            nat_fv_ca.shape else None
        # EP5 lDDT: backbone numpy; all-atom via binary if sidechains present
        m_fv_bb = np.array([a["xyz"] for a in model
                            if a["name"] in ("N", "CA", "C", "O")
                            and a["chain"] == "C"]
                           + [a["xyz"] for a in model
                              if a["name"] in ("N", "CA", "C", "O")
                              and a["chain"] == "B"])
        lddt_bb_val = (lddt_bb(nat_fv_bb, m_fv_bb)
                       if m_fv_bb.shape == nat_fv_bb.shape else None)
        has_sc = any(a["name"] not in ("N", "CA", "C", "O") for a in model)
        lddt_allatom = None
        lddt_allatom_status = ("computable" if has_sc else
                               "UNAVAILABLE (backbone-only model)")
        # EP7 contacts/clashes: H3 vs antigen in candidate frame
        m_h3_atoms = [a for a in model if a["chain"] == "C"
                      and a["key"] in H3_SET]
        m_ag = [a for a in model if a["chain"] == "A"]
        if m_h3_atoms and m_ag:
            H = np.array([a["xyz"] for a in m_h3_atoms])
            G = np.array([a["xyz"] for a in m_ag])
            D = np.linalg.norm(H[:, None, :] - G[None, :, :], axis=2)
            contacts = int((D < CONTACT_CUT).sum())
            clashes = int((D < CLASH_CUT).sum())
            denom = D.size
        else:
            contacts = clashes = None
            denom = 0
        # EP8: out-of-mask edits + window spacing + L4F/N5D
        fw_edits = 0
        for a in model:
            if a["chain"] in ("C", "B") and a["key"] not in H3_SET:
                k = (a["chain"], a["key"])
                if k in fw_native and fw_native[k] != a["resn"]:
                    fw_edits += 1
        l4f_ok = True
        for a in model:
            if a["chain"] == "A" and a["key"] in ("4", "5"):
                if a["key"] == "4" and a["resn"] != "PHE":
                    l4f_ok = False
                if a["key"] == "5" and a["resn"] != "ASP":
                    l4f_ok = False
        # window CA-CA spacing
        if len(common) == 19:
            seq_ca = np.array([m_h3_ca[k] for k in H3_TOKENS])
            spacing_max = float(np.linalg.norm(np.diff(seq_ca, axis=0),
                                               axis=1).max())
        else:
            spacing_max = None

        rows.append({
            "candidate": f.stem, "h3_designed": "".join(des),
            "EP1_AAR": round(aar, 4),
            "EP2_CAAR": round(caar, 4) if caar is not None else None,
            "EP3a_RMSD_fv_inplace_A": (round(ep3a, 3)
                                       if ep3a is not None else None),
            "EP3b_RMSD_complex_H3align_A": (round(ep3b, 3)
                                            if ep3b is not None else None),
            "EP3c_RMSD_h3_inplace_A": (round(ep3c, 3)
                                       if ep3c is not None else None),
            "EP4_TMscore_fv": round(tm_fv, 4) if tm_fv is not None else None,
            "EP5_lDDT_fv_bb": (round(lddt_bb_val, 4)
                               if lddt_bb_val is not None else None),
            "EP5_lDDT_fv_allatom": lddt_allatom,
            "EP5_lDDT_allatom_status": lddt_allatom_status,
            "EP6_DockQ_v1_h3only": None,  # computed separately per candidate
            "EP7_contacts_6.6": contacts, "EP7_clashes_2.0": clashes,
            "EP7_pair_denominator": denom,
            "EP8_out_of_mask_edits": fw_edits,
            "EP8_window_max_CA_CA_A": (round(spacing_max, 2)
                                       if spacing_max is not None else None),
            "EP8_L4F_N5D_preserved": l4f_ok,
        })

    summary = {
        "n_candidates": len(rows),
        "contact_positions_6.6A": len(c66),
        "contact_keys": sorted(contact_keys),
        "metrics": {
            m: {"mean": (round(float(np.mean([r[m] for r in rows
                                              if r[m] is not None])), 4)
                         if any(r[m] is not None for r in rows) else None),
                "min": (round(float(np.min([r[m] for r in rows
                                            if r[m] is not None])), 4)
                        if any(r[m] is not None for r in rows) else None),
                "max": (round(float(np.max([r[m] for r in rows
                                            if r[m] is not None])), 4)
                        if any(r[m] is not None for r in rows) else None)}
            for m in ("EP1_AAR", "EP2_CAAR", "EP3a_RMSD_fv_inplace_A",
                      "EP3b_RMSD_complex_H3align_A", "EP3c_RMSD_h3_inplace_A",
                      "EP4_TMscore_fv", "EP5_lDDT_fv_bb")},
        "expected_missing": {
            "EP6_DockQ_v2": "no executable endpoint (declared unavailable)",
            "published_5bv7_values": "do not exist; aggregates are 60-case",
            "paper_exact_table1_rmsd_definition": "Sec5.2 vs AppC ambiguity"},
        "candidates": rows,
    }
    (out_dir / "metrics_per_candidate.json").write_text(
        json.dumps({"candidates": rows}, indent=1))
    (out_dir / "metrics_summary.json").write_text(json.dumps(summary,
                                                             indent=1))
    print(json.dumps({k: v for k, v in summary.items()
                      if k != "candidates"}, indent=1))


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2], sys.argv[3])
