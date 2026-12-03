from pathlib import Path
p = Path("/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task5_subagent/code/s02_glycan_conformers.py")
t = p.read_text()
start = t.index("    acc = []\n    host_prot = prot_tree")
end = t.index("    manifest[\"sites\"][str(site_m)] = {\"n_accepted\"")
new_block = '''    acc = []          # (phi1, phi2, min_dist, xyz_array)
    for phi1 in range(0, 360, 30):
        for phi2 in range(0, 360, 45):
            a1 = math.radians(phi1); a2 = math.radians(phi2)
            xyz1 = rot_about_point(gxyz, cg, nd2 - cg, a1)                 # phi1: about CG-ND2 (whole glycan)
            c1_idx = next(i for i, (rn, nm, _) in enumerate(man5_atoms) if rn == 1 and nm == "C1")
            c1_pos = xyz1[c1_idx]
            sugar_mask = np.array([rn != 0 for (rn, nm, _) in man5_atoms])
            # phi2: rotate sugar atoms about the ND2-C1 axis
            axis = c1_pos - nd2
            if np.linalg.norm(axis) < 1e-6:
                continue
            xyz2 = xyz1.copy()
            for i in np.where(sugar_mask)[0]:
                xyz2[i] = rot_about_point(xyz1[i:i+1], nd2, axis, a2)[0]
            d, _ = prot_tree.query(xyz2)
            # exclude the host Asn's own atoms from the clash check (its ND2/CG are within 2.5 A of C1 by construction)
            host_xyz = np.array([a.coord.astype(float) for a in heavy(r)])
            dh, _ = cKDTree(host_xyz).query(xyz2)
            ok = np.all(np.where(dh < 2.5, d >= 2.5, True))
            if ok and d.min() >= 1.0:
                acc.append((phi1, phi2, float(np.where(dh < 2.5, 99.0, d).min()), xyz2))
                if len(acc) >= 4:
                    break
        if len(acc) >= 4:
            break
    files = []
    resname_of = {1: "NAG", 2: "NAG", 3: "BMA", 4: "MAN", 5: "MAN", 6: "MAN", 7: "MAN"}
    for i, (phi1, phi2, mind, xyz) in enumerate(acc):
        fn = os.path.join(OUTD, f"N{site_m}_conf{i}.pdb")
        with open(fn, "w") as f:
            k = 0
            for (rn, nm, _), xyz_i in zip(man5_atoms, xyz):
                if nm.startswith("O") or nm in ("C1","C2","C3","C4","C5","C6","C7","C8","N2","NAc","O5","O4","O3","O2","O1","CA","CB","CG","OD1","ND2","O6"):
                    pass
                k += 1
                f.write("ATOM  %5d %-4s %-3s C%4d    %8.3f%8.3f%8.3f  1.00  0.00          %s\\n" % (
                    k, nm[:4].rjust(4) if len(nm) < 4 else nm[:4], resname_of[rn], site_m, xyz_i[0], xyz_i[1], xyz_i[2],
                    nm[0] if nm[0] in "CNO" else "C"))
        files.append(fn)
'''
t = t[:start] + new_block + t[end:]
# fix manifest entries to not reference undefined 'files' for error sites
t = t.replace('"accepted": [{"phi1_deg": a, "phi2_deg": b, "min_prot_dist_A": m} for a, b, m in acc]', '"accepted": [{"phi1_deg": a, "phi2_deg": b, "min_prot_dist_A": m} for a, b, m, _ in acc]')
t = t.replace('accepted[site_m] = files', 'accepted[site_m] = files\n    print(f"site {site_m}: accepted {len(acc)} conformers; min prot dist {[round(x[2],2) for x in acc]}", flush=True)')
# clean the no-op loop in the writer
t = t.replace('''            for (rn, nm, _), xyz_i in zip(man5_atoms, xyz):
                if nm.startswith("O") or nm in ("C1","C2","C3","C4","C5","C6","C7","C8","N2","NAc","O5","O4","O3","O2","O1","CA","CB","CG","OD1","ND2","O6"):
                    pass
                k += 1''', '''            for (rn, nm, _), xyz_i in zip(man5_atoms, xyz):
                k += 1''')
p.write_text(t)
print("patched")
import subprocess
r = subprocess.run(["/bin/bash", "-c", "cd /home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task5_subagent && env -u PYTHONPATH -u PYTHONHOME -u VIRTUAL_ENV /home/boltzmann10/anaconda3/bin/python code/s02_glycan_conformers.py"], capture_output=True, text=True, timeout=900)
print("EXIT", r.returncode); print(r.stdout[-1500:]); print("STDERR", r.stderr[-800:])