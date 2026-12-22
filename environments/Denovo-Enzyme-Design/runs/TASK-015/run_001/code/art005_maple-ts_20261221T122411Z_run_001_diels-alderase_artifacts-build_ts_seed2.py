"""Build idealized planar endo/exo TS-start poses using RDKit embedding.

This avoids any hand-approximation by:
  - Embedding diene and dienophile molecules separately (RDKit embedded+UFF-optimized)
  - Extracting heavy atoms
  - Aligning wing axes precisely
  - Gap = 2.5 Å
"""
import sys
import numpy as np
from rdkit import Chem
from rdkit.Chem import AllChem

def embed_mol(smiles, seed=42):
    mol = Chem.MolFromSmiles(smiles)
    mol = Chem.AddHs(mol)
    res = AllChem.EmbedMolecule(mol, randomSeed=seed)
    assert res == 0, f'embed failed for {smiles}'
    AllChem.UFFOptimizeMolecule(mol, maxIters=200)
    return mol

def heavy_atoms(mol):
    conf = mol.GetConformer()
    atoms = []
    for at in mol.GetAtoms():
        if at.GetAtomicNum() == 1:
            continue
        pos = conf.GetAtomPosition(at.GetIdx())
        atoms.append((at.GetSymbol(), np.array([pos.x, pos.y, pos.z])))
    return atoms

def flat_frame(atoms, wing_idx):
    """Return atoms in xy plane (z=0), wing_idx[0] at origin, wing axis along +x."""
    # Flatten z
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
    # Ensure wing axis is +x
    wing_right_rot = rotated[wing_idx[1]][1]
    if wing_right_rot[0] < 0:
        rotated = [(sym, np.array([-p[0], p[1], -p[2]])) for sym, p in rotated]
    # Final flatten
    avg_z2 = np.mean([p[2] for _, p in rotated])
    rotated = [(sym, np.array([p[0], p[1], p[2] - avg_z2])) for sym, p in rotated]
    return rotated, wing_len

def build(endo=True, gap=2.5):
    # Embed diene; find wings (terminal diene C atoms)
    diene_mol = embed_mol('C=CC=CC(=O)NCc1ccccc1')
    diene_atoms_raw = heavy_atoms(diene_mol)
    # Diene wing atoms: atom 0 (CH2) and atom 3 (CH bearing carbamate)
    # After heavy_atoms filter, indices correspond to heavy atoms in order
    # heavy atoms: 0-CT (C=C), 1-CH, 2-CH, 3-CH (all C), 4-C=O, 5-O, 6-N, 7-CH2, 8-13-phenyl C
    diene_atoms, diene_len = flat_frame(diene_atoms_raw, (0, 3))
    # Diene interior: carbamate side is the same side as atom 4 (carbonyl C)
    carbamate_y = diene_atoms[4][1][1]

    # Embed dienophile; heavy atoms: 0-O, 1-C, 2-CH, 3-CH, 4-C, 5-O, 6-N, 7-CH3
    dienophile_mol = embed_mol('O=C1C=CC(=O)N1C')
    p_atoms_raw = heavy_atoms(dienophile_mol)
    # Wing atoms: heavy atoms 2 and 3 (the two CH in C=C)
    p_atoms, p_len = flat_frame(p_atoms_raw, (2, 3))
    # Scale x to diene wing length
    scale_x = diene_len / p_len
    p_scaled = [(sym, np.array([p[0] * scale_x, p[1], p[2]])) for sym, p in p_atoms]
    # Find imide N atom (index 6)
    N_idx = 6
    N_y = p_scaled[N_idx][1][1]
    # Endo: imide on same side as carbamate
    target_sign = np.sign(carbamate_y) if endo else -np.sign(carbamate_y)
    if np.sign(N_y) != target_sign:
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
    # Find wing distances
    # Diene: wing-left at index 0, wing-right at index 3
    # Dienophile: wing-left at index 8+2=10? No: diene atoms are first len(diene_atoms)
    wing_left = np.linalg.norm(all_atoms[0][1] - all_atoms[dy + 2][1])
    wing_right = np.linalg.norm(all_atoms[3][1] - all_atoms[dy + 3][1])
    print(f'{label}: diene {len(diene_atoms)}, dienophile {len(p_placed)}')
    print(f'  wing left dist: {wing_left:.2f} Å, wing right dist: {wing_right:.2f} Å')

if __name__ == '__main__':
    endo = (len(sys.argv) < 2) or (sys.argv[1] != 'exo')
    build(endo=endo, gap=2.5)
