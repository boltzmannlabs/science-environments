#!/usr/bin/env python3
"""Repair PDB fixed-column formatting of cleaned native complexes (version 2)."""
import os
ROOT = "/home/boltzmann10/new_agent_scienece_env/antibody_design/task_021_abdesign_antibody_binding_retention/run_002_cleanledger_20261129T113300Z"
IN = os.path.join(ROOT, "src/task_021_abdesign_antibody_binding_retention/run_001_subagent_20261129T105945Z/inputs/structures")
AA3 = {'A':'ALA','R':'ARG','N':'ASN','D':'ASP','C':'CYS','Q':'GLN','E':'GLU','G':'GLY','H':'HIS',
       'I':'ILE','L':'LEU','K':'LYS','M':'MET','F':'PHE','P':'PRO','S':'SER','T':'THR','W':'TRP',
       'Y':'TYR','V':'VAL'}
AA1 = {v: k for k, v in AA3.items()}
for pdb in ('5GGS', '6XKR'):
    src = os.path.join(IN, f"{pdb}_HV_LV.pdb")
    dst = os.path.join(IN, f"{pdb}_HV_LV_v2.pdb")
    out = []
    n = 0
    for line in open(src):
        if not line.startswith('ATOM'):
            continue
        # Parse chains/res numbers using existing token positions: ATOM serial atom res chain resid ...
        p = line.split()
        # tokens: ATOM, serial, atomname, resname, chain, resid, x, y, z, occ, bfac, element
        atom, resname, chain, resid = p[2], p[3], p[4], int(p[5])
        x, y, z, occ, bfac = float(p[6]), float(p[7]), float(p[8]), float(p[9]), float(p[10])
        element = atom[0]
        n += 1
        # exact PDB fixed columns: serial 7-11, atom 13-16, res 18-20, chain 22, resid 23-26, xyz 31-54
        prefix = f"ATOM  {n:5d} {atom:<4s}{resname:>3s}"  # 19 chars
        rec = prefix + "  " + chain + f"{resid:4d}    {x:8.3f}{y:8.3f}{z:8.3f}{occ:6.2f}{bfac:6.2f}          {element:>2s}"
        assert len(prefix) == 19 and rec[21] == chain and rec[22:26].strip() == str(resid), (rec[:30], chain, resid)
        out.append(rec)
        if atom == 'O' and resid in (119, 111, 117, 113):
            pass
    # add TER between chains and END
    text = '\n'.join(out) + '\nTER\nEND\n'
    open(dst, 'w').write(text)
    print(pdb, dst, len(out), text[:120].replace('\n', '|'))
