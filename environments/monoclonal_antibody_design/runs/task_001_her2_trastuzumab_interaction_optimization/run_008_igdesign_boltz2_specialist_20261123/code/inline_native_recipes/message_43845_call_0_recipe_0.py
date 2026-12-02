from pathlib import Path
p = Path("/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task1_subagent/execution/run_002_igdesign_codesign/code/s6_s7_metrics.py")
t = p.read_text()
t = t.replace('''    def rmsd_after(pm_pred, pm_xtal, xc):
        cm = sorted(set(pm_pred) & set(pm_xtal))
        A = np.array([pm_pred[n] for n in cm]); B = np.array([pm_xtal[n] for n in cm])
        return float(np.sqrt(((xform(A) - B) ** 2).sum(1).mean()))
    d_vh = rmsd_after(ca_map(atoms, "H"), ca_map(xtal_atoms, "B"))
    d_vl = rmsd_after(ca_map(atoms, "L"), ca_map(xtal_atoms, "A"))''',
'''    def rmsd_after(pm_pred, pm_xtal):
        cm = sorted(set(pm_pred) & set(pm_xtal))
        A = np.array([pm_pred[n] for n in cm]); B = np.array([pm_xtal[n] for n in cm])
        return float(np.sqrt(((xform(A) - B) ** 2).sum(1).mean()))
    d_vh = rmsd_after(ca_map(atoms, "H"), ca_map(xtal_atoms, "B"))
    d_vl = rmsd_after(ca_map(atoms, "L"), ca_map(xtal_atoms, "A"))''')
p.write_text(t)
print("fixed rmsd_after signature")
