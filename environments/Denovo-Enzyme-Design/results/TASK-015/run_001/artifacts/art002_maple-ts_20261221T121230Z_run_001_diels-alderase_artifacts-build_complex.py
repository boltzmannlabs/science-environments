"""Build endo/exo reactant pose from RDKit-embedded diene & dienophile.

Simpler approach: keep molecules flat in xy, place dienophile at z=gap.
Orientation: if N points to +y after the flip logic, that's endo (imide on carbamate side).
"""
import sys
import numpy as np
from rdkit import Chem
from rdkit.Chem import AllChem

def embed(smiles, seed=42):
    mol = Chem.MolFromSmiles(smiles)
    mol = Chem.AddHs(mol)
    res = AllChem.EmbedMolecule(mol, randomSeed=seed)
    assert res == 0
    AllChem.UFFOptimizeMolecule(mol, maxIters=200)
    return mol

def flat_frame(mol, wing_idx):
    conf = mol.GetConformer()
    atoms = []
    for at in mol.GetAtoms():
        pos = conf.GetAtomPosition(at.GetIdx())
        atoms.append((at.GetSymbol(), np.array([pos.x, pos.y, pos.z], dtype=float)))
    avg_z = np.mean([p[2] for _, p in atoms])
    atoms = [(sym, np.array([p[0], p[1], p[2] - avg_z])) for sym, p in atoms]
    wing_left = atoms[wing_idx[0]][1]
    wing_right = atoms[wing_idx[1]][1]
    wing_vec = wing_right - wing_left
    wing_len = np.linalg.norm(wing_vec)
    x_dir = wing_vec / wing_len
    x_flat = np.array([x_dir[0], x_dir[1], 0.0])
    x_flat /= np.linalg.norm(x_flat)
    y_dir = np.array([-x_flat[1], x_flat[0], 0.0])
    new_z = np.cross(x_flat, y_dir)
    R = np.column_stack([x_flat, y_dir, new_z]).T
    rotated = [(sym, R @ p) for sym, p in atoms]
    wing_left_rot = R @ atoms[wing_idx[0]][1]
    rotated = [(sym, p - wing_left_rot) for sym, p in rotated]
    wing_right_rot = rotated[wing_idx[1]][1]
    if wing_right_rot[0] < 0:
        rotated = [(sym, np.array([-p[0], p[1], -p[2]])) for sym, p in rotated]
    return rotated, wing_len

def build(endo=True, gap=2.5):
    diene_mol = embed('C=CC=CC(=O)NCc1ccccc1')
    diene_atoms, diene_wing_len = flat_frame(diene_mol, (0, 3))
    dienophile_mol = embed('O=C1C=CC(=O)N1C')
    p_atoms, p_wing_len = flat_frame(dienophile_mol, (2, 3))
    scale_x = diene_wing_len / p_wing_len
    p_scaled = [(sym, np.array([p[0] * scale_x, p[1], p[2]])) for sym, p in p_atoms]
    # Where is the imide-ring N? Find N
    N_idx = next(i for i, (sym, _) in enumerate(p_scaled) if sym == 'N')
    N_y = p_scaled[N_idx][1][1]
    # Diene carbamate (carbonyl C) side: index 4
    carbamate_y = diene_atoms[4][1][1]
    # Endo: imide on SAME side as carbamate
    # Exo: imide on OPPOSITE side
    target_sign = np.sign(carbamate_y) if endo else -np.sign(carbamate_y)
    if np.sign(N_y) != target_sign:
        # Flip dienophile in-plane (mirror y)
        p_scaled = [(sym, np.array([p[0], -p[1], p[2]])) for sym, p in p_scaled]
    # Place at z=gap
    p_placed = [(sym, np.array([p[0], p[1], p[2] + gap])) for sym, p in p_scaled]
    all_atoms = diene_atoms + p_placed
    label = 'endo' if endo else 'exo'
    path = f'artifacts/pose_{label}_reactant.xyz'
    with open(path, 'w') as f:
        f.write(f'{len(all_atoms)}\n')
        f.write(f'{label} reactant pose\n')
        for sym, p in all_atoms:
            f.write(f'{sym} {p[0]:.6f} {p[1]:.6f} {p[2]:.6f}\n')
    dy = len(diene_atoms)
    wing_left_dist = np.linalg.norm(all_atoms[0][1] - all_atoms[dy + 2][1])
    wing_right_dist = np.linalg.norm(all_atoms[3][1] - all_atoms[dy + 3][1])
    print(f'{label}: diene {len(diene_atoms)} atoms, dienophile {len(p_placed)} atoms')
    print(f'  wing left dist: {wing_left_dist:.2f} Å, wing right dist: {wing_right_dist:.2f} Å, wing_len: {diene_wing_len:.2f}')
    return all_atoms

if __name__ == '__main__':
    endo = (len(sys.argv) < 2) or (sys.argv[1] != 'exo')
    build(endo=endo, gap=2.5)
