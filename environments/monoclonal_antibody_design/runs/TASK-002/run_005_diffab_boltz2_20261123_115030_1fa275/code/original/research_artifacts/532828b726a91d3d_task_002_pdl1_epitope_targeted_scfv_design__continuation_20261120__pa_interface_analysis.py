#!/usr/bin/env python3
"""P-A interface-evidence completion (frozen stage_manifest_CONT.json pilot_P_A).

Deterministic CPU calculators: freesasa (SASA/dSASA) + Biopython NeighborSearch
(clashes, heavy-atom H-bond proxy, contacts). No GPU, no lock.
Method per manifest: dSASA(chain)=SASA(complex)-SASA(chain isolated); epitope
burial for A37/39/40/41/96/98; clash = inter-chain vdW overlap >=1.0 A; H-bond =
donor-acceptor <=3.5 A with angle(D-A-A')>=90 deg heavy-atom proxy; contacts =
any heavy atom <=4.5 A. Cross-check: recomputed epitope coverage vs frozen
epitope_coverage_6 (PASS within +/-1 residue-equivalent).
"""
import csv
import json
import os
import sys
import tempfile
import traceback
from datetime import datetime, timezone

import freesasa
from Bio.PDB import PDBParser, NeighborSearch
from Bio.PDB.PDBIO import PDBIO

W = "/home/boltzmann10/MONOCLONAL_SUBAGENT/fresh_mab_campaign_20261120T071458Z/task_002_pdl1_epitope_targeted_scfv_design"
OUT = f"{W}/continuation_20261120"
EPITOPE = [37, 39, 40, 41, 96, 98]
CONTACT_D = 4.5
HBOND_D = 3.5
HBOND_ANG = 90.0
CLASH_OVERLAP = 1.0
VDW = {"C": 1.70, "N": 1.55, "O": 1.52, "S": 1.80, "P": 1.80, "H": 1.20,
       "SE": 1.90, "FE": 2.00, "ZN": 2.10}

# frozen coverage values from ec_final_ranking.json (read live, not hardcoded)
ranking = json.load(open(f"{W}/pdl1_results/ec_final_ranking.json"))
FROZEN_COV = {r["name"]: r["epitope_coverage_6"] for r in ranking["rows"]}

FILES = [
    ("wbd_066", f"{W}/evaluation/boltz2_wbd/wbd_066/boltz_results_wbd_066/predictions/wbd_066/wbd_066_model_0.pdb", 3),
    ("wbd_035", f"{W}/evaluation/boltz2_wbd/wbd_035/boltz_results_wbd_035/predictions/wbd_035/wbd_035_model_0.pdb", 3),
    ("wc_038", f"{W}/evaluation/boltz2/wc_038/boltz_results_wc_038/predictions/wc_038/wc_038_model_0.pdb", 3),
    ("wbd_002", f"{W}/evaluation/boltz2_wbd/wbd_002/boltz_results_wbd_002/predictions/wbd_002/wbd_002_model_0.pdb", 3),
    ("wbd_098", f"{W}/evaluation/boltz2_wbd/wbd_098/boltz_results_wbd_098/predictions/wbd_098/wbd_098_model_0.pdb", 3),
    ("wbd_067", f"{W}/evaluation/boltz2_wbd/wbd_067/boltz_results_wbd_067/predictions/wbd_067/wbd_067_model_0.pdb", 3),
    ("wc_036", f"{W}/evaluation/boltz2/wc_036/boltz_results_wc_036/predictions/wc_036/wc_036_model_0.pdb", 3),
    ("wc_040", f"{W}/evaluation/boltz2/wc_040/boltz_results_wc_040/predictions/wc_040/wc_040_model_0.pdb", 3),
    ("parent_control", f"{W}/evaluation/boltz2/parent_control/boltz_results_parent_control/predictions/parent_control/parent_control_model_0.pdb", 3),
    ("parent_probe_intact", f"{W}/evaluation/boltz2/parent_probe_intact/boltz_results_parent_probe_intact/predictions/parent_probe_intact/parent_probe_intact_model_0.pdb", 2),
]

def sasa_of(structure_or_path):
    if isinstance(structure_or_path, str):
        s = freesasa.Structure(structure_or_path)
    else:
        s = structure_or_path
    return freesasa.calc(s)

def chain_sasa_iso(chain, tmpdir, tag):
    io = PDBIO()
    io.set_structure(chain)
    p = os.path.join(tmpdir, f"{tag}.pdb")
    io.save(p)
    r = sasa_of(p)
    os.unlink(p)
    return r.totalArea()

def vdw_of(atom):
    e = (atom.element or "?").upper()
    return VDW.get(e)

def main():
    results = []
    parser = PDBParser(QUIET=True)
    tmpdir = tempfile.mkdtemp(prefix="pa_", dir="/home/boltzmann10/.sci/cache/scratch")
    for name, path, expected_chains in FILES:
        rec = {"name": name, "path": path}
        try:
            st = parser.get_structure(name, path)
            model = st[0]
            chains = sorted(c.id for c in model)
            rec["chains"] = chains
            if len(chains) != expected_chains or "A" not in chains:
                rec["error"] = f"chain layout {chains} != expected {expected_chains} with A"
                results.append(rec)
                continue

            # hydrogens?
            atoms = [a for a in model.get_atoms()]
            n_h = sum(1 for a in atoms if (a.element or "").upper() in ("H", "D"))
            rec["n_hydrogens"] = n_h
            rec["hbond_criteria"] = ("heavy-atom proxy D-A<=3.5A, angle(D-A-A')>=90deg"
                                     if n_h == 0 else "hydrogens present but heavy-atom proxy applied for uniformity")

            # SASA complex + isolated chains
            comp = sasa_of(path)
            rec["sasa_complex_A2"] = round(comp.totalArea(), 1)
            dsasa = {}
            for c in model:
                iso = chain_sasa_iso(c, tmpdir, f"{name}_{c.id}")
                dsasa[c.id] = iso
            # dSASA(chain) = SASA(complex) - SASA(chain isolated); but complex SASA is
            # the union; the per-chain buried area uses residue-level sums:
            ra = comp.residueAreas()
            for cid in [c.id for c in model]:
                chain_area_in_complex = sum(ra[cid][k].total for k in ra[cid])
                rec[f"dsasa_{cid}_A2"] = round(dsasa[cid] - chain_area_in_complex, 1)
                rec[f"sasa_iso_{cid}_A2"] = round(dsasa[cid], 1)
            # polar/apolar of buried interface (A vs antibody) from residue areas
            pol = sum(ra[cid][k].polar for cid in ra for k in ra[cid])
            apo = sum(ra[cid][k].apolar for cid in ra for k in ra[cid])
            rec["sasa_complex_polar_A2"] = round(pol, 1)
            rec["sasa_complex_apolar_A2"] = round(apo, 1)

            # NeighborSearch on heavy atoms
            heavy = [a for a in atoms if (a.element or "").upper() not in ("H", "D")]
            ns = NeighborSearch(heavy)

            # clashes: inter-chain vdW overlap >= 1.0 A
            clashes = []
            seen_pairs = set()
            for i, a1 in enumerate(heavy):
                r1 = vdw_of(a1)
                if r1 is None:
                    continue
                for a2 in ns.search(a1.coord, r1 + 2.0 + 0.01, "A"):
                    if a2 is a1:
                        continue
                    key = (id(a1), id(a2))
                    if key in seen_pairs:
                        continue
                    seen_pairs.add((id(a2), id(a1)))
                    r2 = vdw_of(a2)
                    if r2 is None:
                        continue
                    import numpy as np
                    d = np.linalg.norm(a1.coord - a2.coord)
                    overlap = (r1 + r2) - d
                    if overlap >= CLASH_OVERLAP:
                        c1 = a1.get_parent().get_parent().id
                        c2 = a2.get_parent().get_parent().id
                        if c1 != c2:
                            clashes.append({"chains": "".join(sorted([c1, c2])),
                                            "overlap_A": round(float(overlap), 2),
                                            "a1": f"{c1}:{a1.get_parent().id[1]}{a1.get_name()}",
                                            "a2": f"{c2}:{a2.get_parent().id[1]}{a2.get_name()}"})
            rec["clash_pairs_ge1A"] = len(clashes)
            rec["clash_max_overlap_A"] = max((c["overlap_A"] for c in clashes), default=0.0)
            rec["clashes_detail"] = sorted(clashes, key=lambda x: -x["overlap_A"])[:20]

            # H-bonds A<->B and A<->C (heavy-atom proxy)
            DON = {"N", "O", "S"}
            ACC = {"N", "O", "S"}
            hb = {"AB": 0, "AC": 0, "BC": 0}
            import numpy as np
            for a in heavy:
                e = (a.element or "").upper()
                if e not in DON:
                    continue
                for b in ns.search(a.coord, HBOND_D, "A"):
                    if b is a or (b.element or "").upper() not in ACC:
                        continue
                    ca = a.get_parent().get_parent().id
                    cb = b.get_parent().get_parent().id
                    if ca == cb:
                        continue
                    # angle at acceptor: D - A - A' >= 90 deg for some neighbor A' of b
                    ok = False
                    for nb in ns.search(b.coord, 1.9, "A"):
                        if nb is b:
                            continue
                        v1 = a.coord - b.coord
                        v2 = nb.coord - b.coord
                        cosang = float(np.dot(v1, v2) / (np.linalg.norm(v1) * np.linalg.norm(v2)))
                        import math
                        if math.degrees(math.acos(max(-1.0, min(1.0, cosang)))) >= HBOND_ANG:
                            ok = True
                            break
                    if ok:
                        pair = "".join(sorted([ca, cb]))
                        if pair in hb:
                            hb[pair] += 1
            rec["hbonds_AB"] = hb["AB"]
            rec["hbonds_AC"] = hb["AC"]
            rec["hbonds_BC"] = hb.get("BC")

            # epitope contacts
            chainA = model["A"]
            epi_detail = {}
            contacted = 0
            for resn in EPITOPE:
                if resn not in {r.id[1] for r in chainA}:
                    epi_detail[str(resn)] = "MISSING"
                    continue
                res = next(r for r in chainA if r.id[1] == resn)
                res_atoms = [a for a in res.get_atoms() if (a.element or "").upper() not in ("H", "D")]
                hit = set()
                for a in res_atoms:
                    for b in ns.search(a.coord, CONTACT_D, "A"):
                        cb = b.get_parent().get_parent().id
                        if cb != "A":
                            hit.add(cb)
                epi_detail[str(resn)] = sorted(hit) if hit else []
                if hit:
                    contacted += 1
            rec["epitope_contacts"] = epi_detail
            rec["epitope_coverage_recomputed"] = round(contacted / len(EPITOPE), 3)
            frozen = FROZEN_COV.get(name)
            rec["epitope_coverage_frozen"] = frozen
            if frozen is not None:
                diff = abs(contacted / len(EPITOPE) - frozen) * len(EPITOPE)
                rec["coverage_agreement"] = "PASS" if diff <= 1.0 + 1e-9 else "FAIL"
            rec["status"] = "ok"
        except Exception:
            rec["status"] = "error"
            rec["traceback"] = traceback.format_exc()[-2000:]
        results.append(rec)
        print(f"[{name}] status={rec.get('status')} cov_recomp={rec.get('epitope_coverage_recomputed')} "
              f"frozen={rec.get('epitope_coverage_frozen')} agree={rec.get('coverage_agreement')}", flush=True)

    payload = {
        "generated_utc": datetime.now(timezone.utc).isoformat(),
        "manifest": "continuation_20261120/stage_manifest_CONT.json pilot_P_A",
        "calculators": {"freesasa": "python API (ShrakeRupley default)", "biopython": "1.84 NeighborSearch/PDBIO"},
        "criteria": {"contact_A": CONTACT_D, "hbond_da_A": HBOND_D, "hbond_angle_deg": HBOND_ANG,
                     "clash_overlap_A": CLASH_OVERLAP, "epitope_residues_chain_A": EPITOPE},
        "frozen_crosscheck_source": "pdl1_results/ec_final_ranking.json epitope_coverage_6",
        "results": results,
    }
    json.dump(payload, open(f"{OUT}/pa_interface_results.json", "w"), indent=1)
    with open(f"{OUT}/pa_interface_table.csv", "w", newline="") as f:
        wtr = csv.writer(f)
        wtr.writerow(["name", "status", "iptm_screen", "dsasa_B_A2", "dsasa_C_A2", "hbonds_AB", "hbonds_AC",
                      "clash_pairs_ge1A", "clash_max_overlap_A", "epitope_coverage_recomputed",
                      "epitope_coverage_frozen", "coverage_agreement"])
        for r in results:
            wtr.writerow([r["name"], r.get("status"), "", r.get("dsasa_B_A2", ""), r.get("dsasa_C_A2", ""),
                          r.get("hbonds_AB", ""), r.get("hbonds_AC", ""), r.get("clash_pairs_ge1A", ""),
                          r.get("clash_max_overlap_A", ""), r.get("epitope_coverage_recomputed", ""),
                          r.get("epitope_coverage_frozen", ""), r.get("coverage_agreement", "")])
    os.rmdir(tmpdir)
    n_ok = sum(1 for r in results if r["status"] == "ok")
    n_pass = sum(1 for r in results if r.get("coverage_agreement") == "PASS")
    print(f"P-A DONE ok={n_ok}/{len(results)} coverage_agreement_PASS={n_pass}")

if __name__ == "__main__":
    main()
