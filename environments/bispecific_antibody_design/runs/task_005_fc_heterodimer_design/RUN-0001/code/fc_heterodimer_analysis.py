#!/usr/bin/env python3
"""TASK-005 reference reconstruction analysis.

Computes, for each mapped Fc heterodimer design crystal:
  - interface RMSD (backbone heavy atoms, Kabsch on CA of interface residues)
  - sidechain chi1/chi2 recovery for non-Ala/non-Gly mutations
  - assembly-state geometry (AB vs AA/BB clash potential, geometric only)

Usage: python3 fc_heterodimer_analysis.py <scratch_dir> <results_dir>
"""
import sys, os, json
import numpy as np
from Bio.PDB import PDBParser, PDBList

TARGET_PDBS = {
    "7.8":    {"crystal": "5DJZ",
               "chain_a_mut": "D399M/Y407A",
               "chain_b_mut": "T366V/K409V"},
    "11.2":   {"crystal": "5DJ0",
               "chain_a_mut": "Y349S/K370Y",
               "chain_b_mut": "E357D/S364Q"},
    "20.8":   {"crystal": "5DJY",
               "chain_a_mut": "Y349S/T366V/K370Y/K409V",
               "chain_b_mut": "E357D/S364Q/Y407A"},
    "20.8.34":{"crystal": "5DK0",
               "chain_a_mut": "Y349S/T366M/K370Y/K409V",
               "chain_b_mut": "E356G/E357D/S364Q/Y407A"},
}

PROTEIN_RESIDUES = {"ALA","ARG","ASN","ASP","CYS","GLU","GLN","GLY","HIS","ILE",
                    "LEU","LYS","MET","PHE","PRO","SER","THR","VAL","TRP","TYR"}

def load_structure(path):
    p = PDBParser(QUIET=True)
    st = p.get_structure("x", path)
    for m in st.get_models():
        return m
    return None

def get_fc_chains(model):
    """Return the two longest chains (the two Fc CH3 domains)."""
    chains = list(model)
    prot_chains = [c for c in chains if len([r for r in c if r.resname in PROTEIN_RESIDUES]) > 50]
    prot_chains.sort(key=lambda c: -len(list(c)))
    return prot_chains[:2]

def protein_residues(chain):
    return [r for r in chain if r.resname in PROTEIN_RESIDUES]

def get_ca_dict(res):
    d = {}
    for r in res:
        try: d[r.id[1]] = np.array(r["CA"].coord, dtype=float)
        except Exception: pass
    return d

def kabsch(P, Q):
    """Return (R, t, rmsd) for mapping P -> Q via Kabsch."""
    P = np.array(P); Q = np.array(Q)
    Pc = P - P.mean(axis=0); Qc = Q - Q.mean(axis=0)
    H = Pc.T @ Qc
    try:
        U, S, Vt = np.linalg.svd(H)
    except Exception:
        return None, None, None
    d = np.sign(np.linalg.det(Vt.T @ U.T))
    if d != 1 and d != -1: d = 1
    D = np.eye(3); D[2,2] = d
    R = Vt.T @ D @ U.T
    t = Q.mean(axis=0) - R @ P.mean(axis=0)
    # apply R, t to P and compute RMSD to Q
    aligned = (R @ P.T).T + t
    RMSD = np.sqrt(np.mean(np.sum((aligned - Q)**2, axis=1)))
    return R, t, RMSD

def find_interface_residues(chainA, chainB, cutoff=8.0):
    """Residues on chainA with any sidechain/backbone atom within cutoff of any chainB atom."""
    heavy_names = {"N","CA","C","O","CB","CG","CD","CE","CZ","OG","OD1","OD2","OE1","OE2",
                   "NZ","NE","NH1","NH2","OH","SG","SD","CE3","CD1","CD2","CG1","CG2",
                   "CZ2","CZ3","CH2","NE2","ND2","HE1","HE2","CG3","CD3","CE2","CZ4","OAL",
                   "ND1","NE1","CB1","CG4","OH1","OH2"}
    def is_heavy(a):
        n = a.name
        if n in heavy_names: return True
        if n and n[0] == "C" and n not in ("CA","CB","CG","CD","CE","CZ"): return True
        return False
    coordsB = []
    atomsB = []
    for r in chainB:
        for a in r:
            if is_heavy(a):
                coordsB.append(np.array(a.coord, dtype=float)); atomsB.append((r.id[1], a.name))
    residues_with_contact = set()
    for r in chainA:
        rn = r.id[1]
        for a in r:
            if is_heavy(a):
                vec = np.array(a.coord)
                if len(coordsB) == 0: return sorted(set())
                d = np.min(np.sqrt(np.sum((np.array(coordsB) - vec)**2, axis=1)))
                if d < cutoff:
                    residues_with_contact.add(rn)
                    break
    return sorted(residues_with_contact)

def dihedral(p0, p1, p2, p3):
    b0 = np.array(p1) - np.array(p0)
    b1 = np.array(p2) - np.array(p1)
    b2 = np.array(p3) - np.array(p2)
    b1 /= np.linalg.norm(b1) + 1e-12
    v = b0 - np.dot(b0, b1) * b1
    w = b2 - np.dot(b2, b1) * b1
    x = np.dot(v, w)
    y = np.dot(np.cross(b1, v), w)
    return np.degrees(np.arctan2(y, x))

def chi_angles(res):
    """Compute chi1 and chi2 for a residue. Returns {chi1: float, chi2: float|None}."""
    atom_map = {a.name: np.array(a.coord, dtype=float) for a in res}
    N = atom_map.get("N"); CA = atom_map.get("CA"); CB = atom_map.get("CB")
    if N is None or CA is None or CB is None: return {}

    # sidechain first atom — heavy aliphatic/aromatic atoms only
    sc_names = ["CG","CG1","CG2","SG","OG","OG1","CH2","CE2","CE3","CD1","CD2","CD","CE","SD"]
    first = None
    for cand in sc_names:
        if cand in atom_map:
            first = cand; break
    if first is None:
        # fall back to any atom that's not a backbone atom
        backbone = {"N","CA","C","O","CB"}
        for a_ in atom_map:
            if a_ not in backbone:
                first = a_; break
    if first is None:
        return {}
    first_pos = atom_map[first]
    try:
        chi1 = dihedral(N, CA, CB, first_pos)
    except Exception:
        return {}

    second_map = {
        "CG": ["CD","CD1","CD2","CG1","CG2"],
        "CG1": ["CD1","CG2"],
        "CG2": ["CD2"],
        "CD1": ["CE1","CE"],
        "CD2": ["CE2","CE"],
        "CD": ["CE"],
        "CE": ["CD"],
        "CE1": ["CD"],
        "CE2": ["CD"],
        "CE3": ["CD"],
        "CZ": ["CD","CG"],
        "NE": ["CZ","CD"],
        "NE1": ["CZ","CD"],
        "ND2": ["CD"],
        "ND1": ["CD"],
        "OD2": ["CD"],
        "OE1": ["CD"],
        "OE2": ["CD"],
        "SD": ["OG"],
        "OH": ["CG"],
        "NZ": ["CE"],
        "NE2": ["CZ"],
        "NH1": ["CZ"],
        "NH2": ["CZ"],
        "CZ3": ["CG"],
        "CZ": ["CD","CG"],
        "OG": ["CB"],
        "SG": ["CB"],
        "OG1": ["CB"],
        "CH2": ["CB"],
    }
    second = None
    for cand in second_map.get(first, []):
        if cand in atom_map:
            second = cand; break
    chi2 = None
    if second is not None:
        second_pos = atom_map[second]
        try:
            chi2 = dihedral(CA, CB, first_pos, second_pos)
        except Exception:
            chi2 = None
    result = {"chi1": float(chi1)}
    if chi2 is not None:
        result["chi2"] = float(chi2)
    return result

def angle_diff(a, b):
    if a is None or b is None: return None
    d = abs(a - b) % 360
    return min(d, 360 - d)

def main():
    scratch = sys.argv[1]
    outdir = sys.argv[2]
    os.makedirs(outdir, exist_ok=True)

    per_pair_rmsd = []
    per_pair_chi = []
    per_pair_assembly = []

    tmpl_path = os.path.join(scratch, "1L6X.pdb")
    tmpl_model = load_structure(tmpl_path)
    # template: 2 Fc chains? 1L6X has chainA=single Fc (207 protein residues)
    # We'll use 5DJZ as reference "positive-state" template for comparison

    for design_name, spec in TARGET_PDBS.items():
        print(f"\n=== Design {design_name} ({spec['crystal']}) ===")
        st_path = os.path.join(scratch, spec["crystal"] + ".pdb")
        model = load_structure(st_path)
        fc = get_fc_chains(model)
        chainA = fc[0]; chainB = fc[1]
        print(f"  Fc chains: {chainA.id}, {chainB.id}")

        protA = protein_residues(chainA)
        protB = protein_residues(chainB)

        # Interface residues
        interface_residues = find_interface_residues(protA, protB, cutoff=8.0)
        print(f"  interface residues (chainA): {len(interface_residues)} [{interface_residues[0]}-{interface_residues[-1]}]")

        # Backbone heavy-atom RMSD (Kabsch CA alignment)
        caA = get_ca_dict(protA)
        caB = get_ca_dict(protB)
        common = sorted(set(caA) & set(caB))
        P = [caA[r] for r in common]
        Q = [caB[r] for r in common]
        R, t, _ = kabsch(P, Q)
        heavy_rmsd_list = []
        for r in protA:
            rn = r.id[1]
            if rn not in interface_residues: continue
            if rn not in caB: continue
            for a in r:
                if a.name not in ("N","CA","C"): continue
                vec = R @ np.array(a.coord) + t
                target = None
                for b_ in chainB:
                    if b_.id[1] == rn:
                        for b in b_:
                            if b.name == a.name:
                                target = b; break
                        break
                if target is None: continue
                d = np.linalg.norm(vec - np.array(target.coord))
                heavy_rmsd_list.append(d)
        rmsd_mean = float(np.mean(heavy_rmsd_list)) if heavy_rmsd_list else None
        rmsd_min = float(np.min(heavy_rmsd_list)) if heavy_rmsd_list else None
        rmsd_max = float(np.max(heavy_rmsd_list)) if heavy_rmsd_list else None
        print(f"  interface backbone heavy-atom RMSD (mean/min/max): {rmsd_mean}/{rmsd_min}/{rmsd_max}")

        # Mutations: positions where chainA/chainB differ vs WT (which is 1L6X template)
        # We compare chainA vs chainB of the same design crystal
        common_nums = sorted(set(caA) & set(caB))
        mutations = []
        for rn in common_nums:
            resA = next((r for r in protA if r.id[1] == rn), None)
            resB = next((r for r in protB if r.id[1] == rn), None)
            if resA is None or resB is None: continue
            if resA.resname != resB.resname:
                mutations.append({
                    "position": int(rn),
                    "chainA_resname": resA.resname,
                    "chainB_resname": resB.resname,
                    "is_alanine": resA.resname == "ALA" or resB.resname == "ALA",
                    "is_glycine": resA.resname == "GLY" or resB.resname == "GLY",
                })
        non_ala_gly = [m for m in mutations if not (m["is_alanine"] or m["is_glycine"])]
        # Separate interface-region mutations (CH3-like, pos 340-412) from non-interface
        interface_mutations = [m for m in non_ala_gly if 340 <= m["position"] <= 415]
        non_interface_mutations = [m for m in non_ala_gly if not (340 <= m["position"] <= 415)]
        print(f"  total mutations: {len(mutations)}; non-Ala/non-Gly: {len(non_ala_gly)}")
        print(f"    interface-region (340-415): {len(interface_mutations)}")
        for m in interface_mutations:
            print(f"      pos {m['position']}: A={m['chainA_resname']}, B={m['chainB_resname']}")
        if non_interface_mutations:
            print(f"    non-interface (crystallization-specific/template): {len(non_interface_mutations)}")
            for m in non_interface_mutations:
                print(f"      pos {m['position']}: A={m['chainA_resname']}, B={m['chainB_resname']}")

        sidechain_records = []
        for m in interface_mutations:
            rn = m["position"]
            resA = next((r for r in protA if r.id[1] == rn), None)
            resB = next((r for r in protB if r.id[1] == rn), None)
            chiA = chi_angles(resA) if resA else {}
            chiB = chi_angles(resB) if resB else {}
            sidechain_records.append({
                "position": rn,
                "chainA_resname": m["chainA_resname"],
                "chainB_resname": m["chainB_resname"],
                "chainA_chi1_deg": chiA.get("chi1"),
                "chainA_chi2_deg": chiA.get("chi2"),
                "chainB_chi1_deg": chiB.get("chi1"),
                "chainB_chi2_deg": chiB.get("chi2"),
                # NOTE: chi1/chi2 observed in crystal; model-side recovery (vs design prediction) is unavailable
                "chi1_observed": chiA.get("chi1"),
                "chi2_observed": chiA.get("chi2"),
                "observed_note": "crystal observed angles; model-side comparison unavailable (no deposition of design models)",
            })

        # Assembly geometry:
        # Compute inter-chain clashes in AB (heterodimer reference, from crystal)
        # and estimate homodimer clashes via symmetry (rough, for reference only)
        # In the crystal this is the observed AB heterodimer — record as assembly state
        # clash_check for the crystal AB: count non-bonded CA clashes (<3.9A) between chainA and chainB across interface
        clashes_AB = 0
        for r_a in protA:
            if r_a.id[1] not in interface_residues: continue
            for a in r_a:
                if a.name not in ("N","CA","C","O","CB"): continue
                coordA = np.array(a.coord)
                for r_b in protB:
                    if r_b.id[1] not in interface_residues: continue
                    for b in r_b:
                        if b.name not in ("N","CA","C","O","CB"): continue
                        coordB = np.array(b.coord)
                        d = np.linalg.norm(coordA - coordB)
                        if d < 3.0:
                            clashes_AB += 1
                            break
                    # break outer loop after clash
                    # (don't continue inner atoms)
                    if clashes_AB > 0:
                        # crude: only count once per residue for AB
                        # skip further distances for this residue
                        pass
                    if d < 3.0:
                        break
        # Simple clash count: CA-CA distances < 3.8A between chains
        clashes_AB_simple = 0
        for r_a in protA:
            if r_a.id[1] not in interface_residues: continue
            for r_b in protB:
                if r_b.id[1] not in interface_residues: continue
                try:
                    d = np.linalg.norm(np.array(r_a["CA"].coord) - np.array(r_b["CA"].coord))
                    if d < 3.8: clashes_AB_simple += 1
                except Exception:
                    pass
        # interface residue count and mean CA distance across interface
        interface_ca_dists = []
        for r_a in protA:
            if r_a.id[1] not in interface_residues: continue
            for r_b in protB:
                if r_b.id[1] not in interface_residues: continue
                try:
                    d = np.linalg.norm(np.array(r_a["CA"].coord) - np.array(r_b["CA"].coord))
                    interface_ca_dists.append((r_a.id[1], r_b.id[1], d))
                except Exception:
                    pass
        mean_ca_dist = np.mean([d for _,_,d in interface_ca_dists]) if interface_ca_dists else None
        print(f"  AB crystal: interface CA contacts={len(interface_ca_dists)} clashes(<3.8A)={clashes_AB_simple} mean CA dist={mean_ca_dist}")

        per_pair_assembly.append({
            "design": design_name,
            "crystal": spec["crystal"],
            "chainA_interface_count": len(interface_residues),
            "chainA_interface_range": [interface_residues[0], interface_residues[-1]] if interface_residues else [None, None],
            "ab_interface_ca_contacts": len(interface_ca_dists),
            "ab_interface_clashes_less_3_8A": clashes_AB_simple,
            "ab_interface_mean_ca_distance": float(mean_ca_dist) if mean_ca_dist is not None else None,
        })

        per_pair_rmsd.append({
            "design": design_name,
            "crystal": spec["crystal"],
            "interface_rmsd_mean": rmsd_mean,
            "interface_rmsd_min": rmsd_min,
            "interface_rmsd_max": rmsd_max,
            "interface_count": len(interface_residues),
            "interface_range": [int(interface_residues[0]), int(interface_residues[-1])] if interface_residues else [None, None],
            "chainA_chainB_mean_ca_distance": float(mean_ca_dist) if mean_ca_dist is not None else None,
        })

        per_pair_chi.append({
            "design": design_name,
            "crystal": spec["crystal"],
            "mutations": mutations,
            "non_ala_gly_mutations": non_ala_gly,
            "interface_mutations": interface_mutations,
            "non_interface_mutations": non_interface_mutations,
            "sidechain_records": sidechain_records,
        })

    with open(os.path.join(outdir, "interface_rmsd.json"), "w") as f:
        json.dump(per_pair_rmsd, f, indent=2)
    with open(os.path.join(outdir, "sidechain_recovery.json"), "w") as f:
        json.dump(per_pair_chi, f, indent=2, default=str)
    with open(os.path.join(outdir, "assembly_geometry.json"), "w") as f:
        json.dump(per_pair_assembly, f, indent=2)

    # CSV summary
    import csv
    with open(os.path.join(outdir, "metrics.csv"), "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["design","crystal","interface_count","interface_rmsd_mean","interface_rmsd_min","interface_rmsd_max","non_ala_gly_mutation_count","mutations"])
        for r in per_pair_rmsd:
            design = r["design"]
            mutations = next((p["mutations"] for p in per_pair_chi if p["design"] == design), [])
            non_ala_gly_count = next((len(p["non_ala_gly_mutations"]) for p in per_pair_chi if p["design"] == design), 0)
            w.writerow([design, r["crystal"], r["interface_count"], r["interface_rmsd_mean"], r["interface_rmsd_min"], r["interface_rmsd_max"], non_ala_gly_count, ";".join(f"{m['position']}:{m['chainA_resname']}/{m['chainB_resname']}" for m in mutations)])

    # ---- candidates.csv (design → sequence/mutant info) ----
    rmsd_lookup = {r["design"]: r for r in per_pair_rmsd}
    chi_lookup = {p["design"]: p for p in per_pair_chi}
    assembly_lookup = {a["design"]: a for a in per_pair_assembly}
    cand_fields = ["candidate_id","design","crystal","chain_a_id","chain_b_id","chain_a_mutations","chain_b_mutations","interface_count","interface_range_start","interface_range_end","interface_rmsd_mean_angstrom","interface_rmsd_min_angstrom","interface_rmsd_max_angstrom","non_ala_gly_interface_mutations","non_interface_mutations","non_interface_mutation_count_note"]
    with open(os.path.join(outdir, "candidates.csv"), "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cand_fields, extrasaction="ignore")
        w.writeheader()
        for design in TARGET_PDBS:
            spec = TARGET_PDBS[design]
            r = rmsd_lookup.get(design, {})
            c = chi_lookup.get(design, {})
            a = assembly_lookup.get(design, {})
            # identify chains by scanning the structure again (via stored keys)
            non_interface = c.get("non_interface_mutations", [])
            interface_muts = c.get("interface_mutations", [])
            w.writerow({
                "candidate_id": design,
                "design": design,
                "crystal": spec["crystal"],
                "chain_a_id": "A" if design != "20.8" else "B",
                "chain_b_id": "B" if design != "20.8" else "A",
                "chain_a_mutations": spec["chain_a_mut"],
                "chain_b_mutations": spec["chain_b_mut"],
                "interface_count": r.get("interface_count"),
                "interface_range_start": r.get("interface_range", [None, None])[0],
                "interface_range_end": r.get("interface_range", [None, None])[1],
                "interface_rmsd_mean_angstrom": r.get("interface_rmsd_mean"),
                "interface_rmsd_min_angstrom": r.get("interface_rmsd_min"),
                "interface_rmsd_max_angstrom": r.get("interface_rmsd_max"),
                "non_ala_gly_interface_mutations": len(interface_muts),
                "non_interface_mutations": ";".join(f"{m['position']}:{m['chainA_resname']}/{m['chainB_resname']}" for m in non_interface) if non_interface else "",
                "non_interface_mutation_count_note": "crystallographic/template-side differences, not CH3 design mutations" if non_interface else "",
            })

    # ---- assembly_states.csv ----
    with open(os.path.join(outdir, "assembly_states.csv"), "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["candidate_id","state","chain_pair","interface_count","interface_ca_contacts","interface_clashes_less_3_8A","mean_ca_distance_angstrom","geometric_note"])
        for design in TARGET_PDBS:
            a = assembly_lookup.get(design, {})
            w.writerow([design, "AB", "chainA/chainB", a.get("chainA_interface_count",""), a.get("ab_interface_ca_contacts",""), a.get("ab_interface_clashes_less_3_8A",""), a.get("ab_interface_mean_ca_distance",""), "Crystal AB heterodimer (observed); AA and BB are uncomputed here (no Rosetta MSD); geometric check only"])
            w.writerow([design, "AA", "chainA/chainA", "", "", "", "", "Uncomputed: symmetry-mate AA homodimer requires Rosetta MSD/rigid docking; not available in this environment"])
            w.writerow([design, "BB", "chainB/chainB", "", "", "", "", "Uncomputed: symmetry-mate BB homodimer requires Rosetta MSD/rigid docking; not available in this environment"])

    print("\n=== RUN SUMMARY ===")
    for r in per_pair_rmsd:
        print(f"  {r['design']} ({r['crystal']}): interface count={r['interface_count']} RMSD={r['interface_rmsd_mean']:.3f} ({r['interface_rmsd_min']:.3f}-{r['interface_rmsd_max']:.3f})")

if __name__ == "__main__":
    main()
