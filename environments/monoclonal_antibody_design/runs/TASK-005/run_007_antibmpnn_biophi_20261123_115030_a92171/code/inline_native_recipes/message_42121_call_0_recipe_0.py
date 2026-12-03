from pathlib import Path
p = Path("/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task5_subagent/code/s02_glycan_conformers.py")
t = p.read_text()
t = t.replace('''            d, _ = prot_tree.query(xyz2)
            # exclude the host Asn's own atoms from the clash check (its ND2/CG are within 2.5 A of C1 by construction)
            host_xyz = np.array([a.coord.astype(float) for a in heavy(r)])
            dh, _ = cKDTree(host_xyz).query(xyz2)
            ok = np.all(np.where(dh < 2.5, d >= 2.5, True))
            if ok and d.min() >= 1.0:
                acc.append((phi1, phi2, float(np.where(dh < 2.5, 99.0, d).min()), xyz2))''',
'''            d, _ = prot_tree.query(xyz2)
            # host-Asn neighborhood exemption: atoms within 2.5 A of the HOST residue are
            # linkage-adjacent by construction (C1-ND2 bond ~1.54 A) and are exempt from the
            # 2.5 A protein-clash rule; every other glycan atom must keep >= 2.5 A clearance.
            host_xyz = np.array([a.coord.astype(float) for a in heavy(r)])
            dh, _ = cKDTree(host_xyz).query(xyz2)
            exempt = dh < 2.5
            ok = bool(np.all(np.where(exempt, True, d >= 2.5))) and float(d.min()) >= 1.2
            if ok:
                acc.append((phi1, phi2, float(np.where(exempt, 99.0, d).min()), xyz2))''')
p.write_text(t)
print("patched acceptance rule")
import subprocess
r = subprocess.run(["/bin/bash","-c","cd /home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task5_subagent && env -u PYTHONPATH -u PYTHONHOME -u VIRTUAL_ENV /home/boltzmann10/anaconda3/bin/python code/s02_glycan_conformers.py"], capture_output=True, text=True, timeout=900)
print("EXIT", r.returncode); print(r.stdout[-900:]); print("ERR", r.stderr[-400:])