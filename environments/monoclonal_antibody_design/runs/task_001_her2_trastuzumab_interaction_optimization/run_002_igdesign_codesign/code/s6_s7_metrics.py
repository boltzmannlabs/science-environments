"""S6+S7 driver: compute all matched metrics for the 8 candidates + reference from the
local Boltz2 trimer predictions.

Per construct (identical for reference and candidates):
  - trimer ipTM/ptm/complex iplddt from confidence json
  - per-pair chain ipTM: pair_chains_iptm['H']['C'] (VH-HER2) and ['L']['C'] (VL-HER2)
  - CDR-local pLDDT: mean pLDDT over mask (a) positions per chain from plddt npz
  - Prodigy dG on extracted VH-HER2 and VL-HER2 pair PDBs (chains H+C / L+C), identical prep
  - retention A/B/C/D vs crystal (frozen sets), clashes <2.2 A
Reference trimer lives in raw/ev0_reference_records/boltz_run_attempt3/... (same flags/seed).
Writes raw/metrics_confidence_energy.json (S6) and raw/metrics_retention_geometry.json (S7).
"""
import json, sys, subprocess, tempfile, shutil, re
import numpy as np
from pathlib import Path

RUN = Path("/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task1_subagent/execution/run_002_igdesign_codesign")
sys.path.insert(0, str(RUN / "code"))
from boltz_metrics import parse_pdb_atoms, interface_contacts, kabsch_rmsd, clash_count, parse_confidence

REF_DIR = RUN / "raw/ev0_reference_records/boltz_run_attempt3/boltz_results_reference_trimer/predictions/reference_trimer"
CAND_ROOT = RUN / "raw/boltz2_candidates"
PRODIGY = "/home/boltzmann10/anaconda3/envs/struct-filter/bin/prodigy"  # local twin

manifest = json.load(open(RUN / "inputs/prep_manifest.json"))
mask = json.load(open(RUN / "inputs/mask_declaration.json"))
cands = json.load(open(RUN / "inputs/candidates_verified.json"))
analysis = json.load(open("/home/boltzmann10/MONOCLONAL_SUBAGENT/task_001_her2_trastuzumab_interaction_optimization/dossier/derived/1n8z_analysis.json"))

crystal_her2 = {int(r.split(":")[0][1:]) for r in manifest["crystal_epitope_targets"]["her2_5A_19"]}
crystal_pairs = {(ab, ag) for ab, ag, _ in analysis["contacts_5A"]["closest_pairs"]}
LOOPS = {  # HER2 epitope loops (deposited C numbering)
    "loop1_C557-561": {"her2": range(557, 562)},
    "loop2_C570-573": {"her2": range(570, 574)},
    "loop3_C593-605": {"her2": range(593, 606)},
}
def _loop_cdr_map():
    """Derive each loop's corresponding CDR positions from the CRYSTAL <5A contacts,
    keeping only antibody positions inside mask (a). A loop is retained by a construct
    when >=1 of its crystal-derived CDR positions still contacts that loop."""
    _, _, xtal_pairs = interface_contacts(parse_pdb_atoms(RUN / "inputs/1n8z_bac_complex.pdb"), {"B", "A"}, {"C"}, 5.0)
    m = {}
    for lname, spec in LOOPS.items():
        pos = set()
        for (c1, n1), (c2, n2) in xtal_pairs:
            if c2 != "C" or n2 not in spec["her2"]:
                continue
            ch = "VH" if c1 == "B" else "VL"
            windows = MASK_VH if ch == "VH" else MASK_VL
            if any(a <= n1 <= b for a, b in windows):
                pos.add((ch, n1))
        m[lname] = pos
    return m
MASK_VH = [(26, 33), (51, 58), (97, 109)]
MASK_VL = [(27, 32), (50, 52), (89, 97)]
LOOP_CDR = _loop_cdr_map()

xtal_atoms = parse_pdb_atoms(RUN / "inputs/1n8z_bac_complex.pdb")

def chain_of_len(atoms, n):
    counts = {}
    for c, resn, *_ in [(a[0], a[1], *a[2:]) for a in atoms]:
        counts.setdefault(c, set()).add(resn)
    for c, s in counts.items():
        if len(s) == n:
            return c
    raise KeyError(n)

def ca_map(atoms, chain):
    return {n: np.array([x, y, z]) for c, n, ic, aa, an, x, y, z in atoms if c == chain and an == "CA"}

def extract_pair_pdb(src, chains_keep, dst):
    """Write a PDB containing only the named chains (records unchanged)."""
    with open(src) as f, open(dst, "w") as o:
        for l in f:
            if l.startswith(("ATOM", "TER", "END")) and (not l.startswith(("TER", "END")) or True):
                if l.startswith(("ATOM", "HETATM")) and l[21] not in chains_keep:
                    continue
                o.write(l)
                if l.startswith("ATOM") and False:
                    pass
    # compact: also drop TER between removed chains is unnecessary for prodigy

def plddt_chain_means(npz_path):
    z = np.load(npz_path)
    key = "plddt" if "plddt" in z.files else z.files[0]
    arr = z[key].reshape(-1)
    # chain order = C(607), H(120), L(107) per fasta order
    out = {}
    off = 0
    for ch, n in (("C", 607), ("H", 120), ("L", 107)):
        out[ch] = arr[off:off + n]
        off += n
    return out

def mask_mean(vals, windows):
    idx = [i for a, b in windows for i in range(a - 1, b)]
    return float(np.mean(vals[idx]))

def prodigy_dg(pdb):
    r = subprocess.run([PRODIGY, str(pdb)], capture_output=True, text=True)
    out = r.stdout + r.stderr
    m = re.search(r"Predicted binding affinity \(kcal\.mol-1\):\s*([-\d.]+)", out)
    return float(m.group(1)) if m else None

def compute_construct(cid, pdb_path, conf_path, npz_path):
    atoms = parse_pdb_atoms(pdb_path)
    HC, VHC, VLC = "C", "H", "L"
    conf = parse_confidence(conf_path)
    pci = conf.get("pair_chains_iptm") or {}   # numeric chain-order keys: 0=C(HER2), 1=H(VH), 2=L(VL)
    iptm_vh_her2 = (pci.get("1") or {}).get("0")
    iptm_vl_her2 = (pci.get("2") or {}).get("0")
    iptm_vh_vl = (pci.get("1") or {}).get("2")
    # CDR pLDDT
    pm = plddt_chain_means(npz_path)
    cdr_plddt_vh = mask_mean(pm["H"], MASK_VH)
    cdr_plddt_vl = mask_mean(pm["VL".replace("VL", "L")], MASK_VL)
    # retention
    _, her2_contacts, pairs = interface_contacts(atoms, {VHC, VLC}, {HC}, 5.0)
    pred_her2 = {n for (c, n) in her2_contacts}
    recall_A = len(pred_her2 & crystal_her2) / len(crystal_her2)
    pred_pairs = {(f"{c1}{n1}", f"{c2}{n2}") for ((c1, n1), (c2, n2)) in pairs}
    hits = 0
    for ab, ag in crystal_pairs:
        abn, agn = int(ab[1:]), int(ag[1:])
        ab_out = f"H{abn}" if ab[0] == "B" else f"L{abn}"
        if (ab_out, f"C{agn}") in pred_pairs:
            hits += 1
    metric_C = hits / len(crystal_pairs)
    loops_kept = 0
    loop_detail = {}
    pred_pairs_mapped = {((("VH" if c1 == "H" else "VL"), n1), n2) for ((c1, n1), (c2, n2)) in pairs if c2 == HC}
    for lname, spec in LOOPS.items():
        ok = False
        for ((ch, n1), n2) in pred_pairs_mapped:
            if n2 in spec["her2"] and (ch, n1) in LOOP_CDR[lname]:
                ok = True
                break
        loop_detail[lname] = ok
        loops_kept += ok
    metric_B = loops_kept / 3.0
    clashes = clash_count(atoms, {VHC, VLC}, {HC}, 2.2)
    # metric D: antibody CA RMSD after HER2 superposition
    hp, hx = ca_map(atoms, "C"), ca_map(xtal_atoms, "C")
    common = sorted(set(hp) & set(hx))
    P = np.array([hp[n] for n in common]); Q = np.array([hx[n] for n in common])
    rmsd_her2 = kabsch_rmsd(P, Q)
    Pc = P - P.mean(0); Qc = Q - Q.mean(0)
    H = Pc.T @ Qc; U, S, Vt = np.linalg.svd(H)
    d = np.sign(np.linalg.det(Vt.T @ U.T)); R = Vt.T @ np.diag([1, 1, d]) @ U.T
    def xform(A): return (A - P.mean(0)) @ R + Q.mean(0)
    def rmsd_after(pm_pred, pm_xtal):
        cm = sorted(set(pm_pred) & set(pm_xtal))
        A = np.array([pm_pred[n] for n in cm]); B = np.array([pm_xtal[n] for n in cm])
        return float(np.sqrt(((xform(A) - B) ** 2).sum(1).mean()))
    d_vh = rmsd_after(ca_map(atoms, "H"), ca_map(xtal_atoms, "B"))
    d_vl = rmsd_after(ca_map(atoms, "L"), ca_map(xtal_atoms, "A"))
    return {
        "confidence": {"trimer_iptm": conf.get("iptm"), "trimer_ptm": conf.get("ptm"),
                        "complex_iplddt": conf.get("complex_iplddt"),
                        "pair_iptm_VH_HER2": iptm_vh_her2, "pair_iptm_VL_HER2": iptm_vl_her2, "pair_iptm_VH_VL": iptm_vh_vl},
        "cdr_plddt": {"VH_mask_a": cdr_plddt_vh, "VL_mask_a": cdr_plddt_vl},
        "retention": {"recall_A": recall_A, "metric_B_loops": metric_B, "loop_detail": loop_detail,
                       "metric_C_pairs": metric_C, "rmsd_D_VH_A": d_vh, "rmsd_D_VL_A": d_vl,
                       "her2_ca_rmsd_A": rmsd_her2},
        "clashes_lt2p2A": clashes,
    }

records = {}
# reference
records["REFERENCE"] = compute_construct("REFERENCE", REF_DIR / "reference_trimer_model_0.pdb",
                                          REF_DIR / "confidence_reference_trimer_model_0.json",
                                          REF_DIR / "plddt_reference_trimer_model_0.npz")
# candidates
for c in cands["candidates"]:
    cid = c["candidate_id"]
    d = CAND_ROOT / cid / f"boltz_results_{cid}" / "predictions" / cid
    records[cid] = compute_construct(cid, d / f"{cid}_model_0.pdb", d / f"confidence_{cid}_model_0.json",
                                      d / f"plddt_{cid}_model_0.npz")

# Prodigy dG on extracted VH-HER2 and VL-HER2 pairs (identical prep for all constructs)
tmp = RUN / "raw/prodigy_pairs"
tmp.mkdir(parents=True, exist_ok=True)
def pairs_for(pdb_path, tag):
    hc = tmp / f"{tag}_VH_HER2.pdb"; lc = tmp / f"{tag}_VL_HER2.pdb"
    extract_pair_pdb(pdb_path, {"H", "C"}, hc)
    extract_pair_pdb(pdb_path, {"L", "C"}, lc)
    return hc, lc

prodigy = {}
for tag, pdb in [("REFERENCE", REF_DIR / "reference_trimer_model_0.pdb")] + \
                [(c["candidate_id"], CAND_ROOT / c["candidate_id"] / f"boltz_results_{c['candidate_id']}" / "predictions" / c["candidate_id"] / f"{c['candidate_id']}_model_0.pdb") for c in cands["candidates"]]:
    hc, lc = pairs_for(pdb, tag)
    prodigy[tag] = {"dG_VH_HER2": prodigy_dg(hc), "dG_VL_HER2": prodigy_dg(lc),
                     "pair_pdbs": {"VH_HER2": str(hc.relative_to(RUN)), "VL_HER2": str(lc.relative_to(RUN))}}

out = {"protocol": "matched local Boltz2 trimer lane (EV-0-qualified): identical YAML msa:empty input, seed 20261123, recycling 3, sampling 200, diffusion_samples 1; reference and candidates in one protocol; Prodigy on identically extracted VH-HER2/VL-HER2 pair PDBs",
       "records": records, "prodigy": prodigy}
json.dump(out, open(RUN / "raw/metrics_confidence_energy.json", "w"), indent=2)

# split for S7 file
ret = {k: {"retention": v["retention"], "clashes_lt2p2A": v["clashes_lt2p2A"]} for k, v in records.items()}
json.dump({"protocol": out["protocol"], "gate": {"recall_A_min": 0.5, "loops_min": 2, "clashes_max": 3},
            "records": ret}, open(RUN / "raw/metrics_retention_geometry.json", "w"), indent=2)
print(json.dumps({k: {"recall_A": round(v["retention"]["recall_A"], 3), "B": round(v["retention"]["metric_B_loops"], 2),
                       "C": round(v["retention"]["metric_C_pairs"], 3), "clashes": v["clashes_lt2p2A"],
                       "iptm": round(v["confidence"]["trimer_iptm"], 3),
                       "dG_VH": (prodigy[k]["dG_VH_HER2"] if k in prodigy else None)} for k, v in records.items()}, indent=1))
