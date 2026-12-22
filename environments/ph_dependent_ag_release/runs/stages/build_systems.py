import gemmi
import math
import numpy as np

def kabsch_rotation(ref_positions, tgt_positions):
    ref_center = ref_positions.mean(axis=0)
    tgt_center = tgt_positions.mean(axis=0)
    ref_c = ref_positions - ref_center
    tgt_c = tgt_positions - tgt_center
    H = ref_c.T @ tgt_c
    U, S, Vt = np.linalg.svd(H)
    d = np.sign(np.linalg.det(U @ Vt))
    D = np.diag([1, 1, d])
    R = U @ D @ Vt
    return R, tgt_center - R @ ref_center

def build_pdb(cif_path, out_path):
    st = gemmi.read_structure(cif_path)
    st.remove_ligands_and_waters()
    st.remove_alternative_conformations()

    # fully-formed reference dict (first occurrence per residue name)
    ref_residues = {}
    for chain in st[0]:
        for res in chain:
            name = res.name
            if name not in ref_residues:
                ref_residues[name] = res

    # sidechain bond pairs for scale computation
    sidechain = {
        'GLN': [('CG', 'CB'), ('CD', 'CG'), ('OE1', 'CD'), ('NE2', 'CD')],
        'ASN': [('CG', 'CB'), ('OD1', 'CG'), ('ND2', 'CG')],
        'LYS': [('CG', 'CB'), ('CD', 'CG'), ('CE', 'CD'), ('CZ', 'CE'), ('NZ', 'CZ')],
        'ARG': [('CG', 'CB'), ('CD', 'CG'), ('NE', 'CD'), ('CZ', 'NE'), ('NH1', 'CZ'), ('NH2', 'CZ')],
        'HIS': [('CG', 'CB'), ('ND1', 'CG'), ('CD2', 'CG'), ('CE1', 'ND1'), ('NE2', 'CD2')],
        'GLU': [('CG', 'CB'), ('CD', 'CG'), ('OE1', 'CD'), ('OE2', 'CD')],
        'ASP': [('CG', 'CB'), ('OD1', 'CG'), ('OD2', 'CG')],
        'MET': [('CG', 'CB'), ('SD', 'CG'), ('CE', 'SD')],
        'PHE': [('CG', 'CB'), ('CD1', 'CG'), ('CD2', 'CG'), ('CE1', 'CD1'), ('CE2', 'CD2'), ('CZ', 'CE1')],
        'TYR': [('CG', 'CB'), ('CD1', 'CG'), ('CD2', 'CG'), ('CE1', 'CD1'), ('CE2', 'CD2'), ('CZ', 'CE1'), ('OH', 'CZ')],
        'TRP': [('CG', 'CB'), ('CD1', 'CG'), ('CE2', 'CD1'), ('CD2', 'CG'), ('CE3', 'CD2'), ('CZ2', 'CE2'), ('CZ3', 'CE3'), ('CH2', 'CD1')],
        'LEU': [('CG', 'CB'), ('CD1', 'CG'), ('CD2', 'CG')],
        'ILE': [('CG1', 'CB'), ('CG2', 'CB'), ('CD1', 'CG1')],
        'VAL': [('CG1', 'CB'), ('CG2', 'CB')],
        'SER': [('OG', 'CB')],
        'THR': [('OG1', 'CB')],
        'ALA': [('CB', 'CA')],
        'CYS': [('SG', 'CB')],
        'PRO': [('CD', 'CG')],
        'GLY': [],
    }

    for chain in st[0]:
        for res in list(chain):
            name = res.name
            if name not in ref_residues: continue
            excluded = {'H1', 'H2', 'H3'}  # terminal-N hydrogens added by addHydrogens
            ref = ref_residues[name]
            ref_atoms = {a.name: a for a in ref if a.name not in excluded}
            target_atoms = {a.name: a for a in res if a.name not in excluded}
            missing = {n for n in ref_atoms if n not in target_atoms}
            if not missing: continue

            overlap_names = list(target_atoms.keys() & ref_atoms.keys())
            if len(overlap_names) < 2:
                print(f'  skip {name} seqid {res.seqid.num}: <2 overlap'); continue
            target_pos = np.array([[target_atoms[n].pos.x, target_atoms[n].pos.y, target_atoms[n].pos.z] for n in overlap_names])
            ref_pos = np.array([[ref_atoms[n].pos.x, ref_atoms[n].pos.y, ref_atoms[n].pos.z] for n in overlap_names])
            R, translation = kabsch_rotation(ref_pos, target_pos)

            # Scale factor from target vs ref CB length (if both exist)
            scale = 1.0
            if 'CB' in target_atoms and 'CB' in ref_atoms and 'CA' in target_atoms and 'CA' in ref_atoms:
                tgt_ca = np.array([target_atoms['CA'].pos.x, target_atoms['CA'].pos.y, target_atoms['CA'].pos.z])
                tgt_cb = np.array([target_atoms['CB'].pos.x, target_atoms['CB'].pos.y, target_atoms['CB'].pos.z])
                ref_ca = np.array([ref_atoms['CA'].pos.x, ref_atoms['CA'].pos.y, ref_atoms['CA'].pos.z])
                ref_cb = np.array([ref_atoms['CB'].pos.x, ref_atoms['CB'].pos.y, ref_atoms['CB'].pos.z])
                tgt_cb_len = np.linalg.norm(tgt_cb - tgt_ca)
                ref_cb_len = np.linalg.norm(ref_cb - ref_ca)
                if ref_cb_len > 1e-6 and tgt_cb_len > 1e-6:
                    scale = tgt_cb_len / ref_cb_len

            for atom_name in sorted(missing):
                ref_atom = ref_atoms[atom_name]
                ref_pos_arr = np.array([ref_atom.pos.x, ref_atom.pos.y, ref_atom.pos.z])
                ref_centered = ref_pos_arr - ref_pos.mean(axis=0)
                new_pos_arr = scale * (R @ ref_centered) + target_pos.mean(axis=0)
                new_pos = gemmi.Position(new_pos_arr[0], new_pos_arr[1], new_pos_arr[2])
                new_atom = gemmi.Atom()
                new_atom.name = atom_name
                new_atom.element = ref_atom.element
                new_atom.pos = new_pos
                new_atom.altloc = ' '
                new_atom.occ = 1.0
                res.add_atom(new_atom)
            print(f'  chain {chain.name} {name} seqid {res.seqid.num}: added {sorted(missing)} (scale={scale:.3f})')

    # Add OXT to terminal residues
    aa_names = ('ALA','ARG','ASN','ASP','CYS','GLN','GLU','GLY','HIS','ILE','LEU','LYS','MET','PHE','PRO','SER','THR','TRP','TYR','VAL')
    for chain in st[0]:
        res_list = list(chain)
        non_water = [r for r in res_list if not r.is_water() and r.name in aa_names]
        last = non_water[-1]
        has_oxt = any(a.name == 'OXT' for a in last)
        if not has_oxt:
            C_pos = None; O_pos = None
            for a in last:
                if a.name == 'C': C_pos = a.pos
                elif a.name == 'O': O_pos = a.pos
            if C_pos is not None and O_pos is not None:
                dx = O_pos.x - C_pos.x
                dy = O_pos.y - C_pos.y
                dz = O_pos.z - C_pos.z
                norm = math.sqrt(dx*dx + dy*dy + dz*dz)
                if norm > 1e-6:
                    oxt_pos = gemmi.Position(C_pos.x + dx/norm * 0.123,
                                              C_pos.y + dy/norm * 0.123,
                                              C_pos.z + dz/norm * 0.123)
                    oxt_atom = gemmi.Atom()
                    oxt_atom.name = 'OXT'
                    oxt_atom.element = gemmi.Element('O')
                    oxt_atom.pos = oxt_pos
                    oxt_atom.altloc = ' '
                    oxt_atom.occ = 1.0
                    last.add_atom(oxt_atom)
                    print(f'  chain {chain.name}: added OXT to {last.name} seqid {last.seqid.num}')

    with open(out_path, 'w') as fh:
        fh.write(st.make_pdb_string())
    print('wrote', out_path)

build_pdb('inputs/raw/9HUO.cif', 'inputs/processed/A01_raw_complete2.pdb')
build_pdb('inputs/raw/9HUB.cif', 'inputs/processed/D11_raw_complete2.pdb')
