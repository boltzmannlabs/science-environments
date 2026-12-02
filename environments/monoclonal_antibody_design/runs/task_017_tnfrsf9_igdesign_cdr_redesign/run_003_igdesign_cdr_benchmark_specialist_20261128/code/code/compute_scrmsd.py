#!/usr/bin/env python3
"""scRMSD: CA RMSD of AF2-predicted Fv vs 6MI2 reference after framework superposition.

Protocol (this run's own, documented):
- Reference: 6MI2 chain A (VH) / chain B (VL); variable domains located by exact
  match of the IMGT fwr1..fwr4 var-domain sequences (VH 116 aa / VL 109 aa).
- Model: AF2-Multimer (ColabFold, alphafold2_multimer_v3, 5 models, no templates,
  rank_by=multimer) rank_001 PDB. Chains identified by framework signature
  (VH[:25]+VH[33:50]); the predicted VH is verified to equal the designed VH
  sequence exactly before scoring.
- Candidate VH differs from reference VH only inside CDR positions (all chains
  116 aa), so residue correspondence is positional.
- Alignment: framework CA atoms = all Fv residues EXCEPT HCDR1/2/3 (0-based
  25..32, 50..57, 96..104 in the VH var domain). Kabsch superposition.
- Reported: CA RMSD over HCDR1, HCDR2, HCDR3, HCDR123 (union), Fv (all 225).
"""
import sys, json, glob
import numpy as np
from Bio.PDB.PDBParser import PDBParser
from Bio.SeqUtils import seq1

REF_VH = "EVQLVQSGAEVKKPGESLRISCKGSGYSFSTYWISWVRQMPGKGLEWMGKIYPGDSYTNYSPSFQGQVTISADKSISTAYLQWSSLKASDTAMYYCARGYGIFDYWGQGTLVTVSS"
REF_VL = "SYELTQPPSVSVSPGQTASITCSGDNIGDQYAHWYQQKPGQSPVLVIYQDKNRPSGIPERFSGSNSGNTATLTISGTQAMDEADYYCATYTGFGSLAVFGGGTKLTVLG"
CDR = {"HCDR1": (25, 33), "HCDR2": (50, 58), "HCDR3": (96, 105)}
FW_SIG = REF_VH[:25] + REF_VH[33:50]  # framework segments flanking CDR1/CDR2

def chain_ca(struct, chain_id):
    out = []
    for res in struct[0][chain_id]:
        if res.id[0] != " ":
            continue
        try:
            ca = res["CA"]
        except KeyError:
            continue
        out.append((res.id[1], seq1(res.get_resname()), np.array(ca.get_coord(), float)))
    return out

def kabsch(P, Q):
    Pc, Qc = P - P.mean(0), Q - Q.mean(0)
    V, S, W = np.linalg.svd(Pc.T @ Qc)
    d = np.sign(np.linalg.det(V @ W))
    R = V @ np.diag([1, 1, d]) @ W
    return float(np.sqrt((((Pc @ R) - Qc) ** 2).sum() / len(P))), R, P.mean(0), Q.mean(0)

def scrmsd(model_pdb, exp_vh, label):
    p = PDBParser(QUIET=True)
    ref = p.get_structure("ref", REF_PDB)
    mob = p.get_structure("mob", model_pdb)

    refA, refB = chain_ca(ref, "A"), chain_ca(ref, "B")
    ia = "".join(r[1] for r in refA).find(REF_VH)
    ib = "".join(r[1] for r in refB).find(REF_VL)
    assert ia >= 0 and ib >= 0, "reference var domains not found in 6MI2"
    refVH = np.array([r[2] for r in refA[ia:ia + 116]])
    refVL = np.array([r[2] for r in refB[ib:ib + 109]])

    mobVH = mobVL = None
    seq_check = None
    for c in mob[0]:
        res = chain_ca(mob, c.id)
        s = "".join(r[1] for r in res)
        fw = s[:25] + s[33:50]
        if fw == FW_SIG and len(s) >= 105:
            mobVH = np.array([r[2] for r in res[:116]])
            seq_check = s[:116]
        elif REF_VL in s:
            j = s.find(REF_VL)
            mobVL = np.array([r[2] for r in res[j:j + 109]])
    assert mobVH is not None and mobVL is not None, f"{label}: model chains not identified"

    ref_all = np.vstack([refVH, refVL])
    mob_all = np.vstack([mobVH, mobVL])
    cdr_idx = set()
    for a, b in CDR.values():
        cdr_idx.update(range(a, b))
    fw = [i for i in range(len(ref_all)) if not (i < 116 and i in cdr_idx)]
    rmsd_fw, R, cm_p, cm_q = kabsch(mob_all[fw], ref_all[fw])
    mob_fit = (mob_all - cm_p) @ R + cm_q

    out = {"label": label, "model": model_pdb.split("/")[-1][:60],
           "seq_match": seq_check == exp_vh, "framework_rmsd": round(rmsd_fw, 4)}
    for name, (a, b) in CDR.items():
        out[name] = round(float(np.sqrt(((mob_fit[a:b] - ref_all[a:b]) ** 2).sum() / (b - a))), 4)
    d = np.array([np.linalg.norm(mob_fit[i] - ref_all[i]) for i in sorted(cdr_idx)])
    out["HCDR123"] = round(float(np.sqrt((d ** 2).mean())), 4)
    out["Fv"] = round(float(np.sqrt(((mob_fit - ref_all) ** 2).sum() / len(ref_all))), 4)
    return out

if __name__ == "__main__":
    T = "/home/boltzmann10/agent_scientist_boltpro_tols_scitenist_modify/science-environments/environments/antibody_design/src/task_017_tnfrsf9_igdesign_cdr_redesign"
    REF_PDB = f"{T}/runs/20261112_tnfrsf9_igdesign_reconstruction/inputs/reference_structure_6MI2.pdb"
    fold = {f["id"]: f for f in json.load(open(f"{T}/runs/20261112_tnfrsf9_igdesign_reconstruction/fold_set.json"))}
    results = []
    for tag in sys.argv[1:]:
        pdb = sorted(glob.glob(f"/home/boltzmann10/.sci/workspace/outputs/{tag}/**/*_unrelaxed_rank_001_*.pdb", recursive=True))
        assert len(pdb) == 1, f"{tag}: {len(pdb)} rank1 pdbs"
        results.append(scrmsd(pdb[0], fold[tag]["vh"], tag))
    print(json.dumps(results, indent=1))
