"""Energy scan along wing-gap for endo/exo approaches, using RDKit-embedded molecules.

Proper planar poses with hydrogens:
  - Embed each molecule with UFF
  - Flatten to xy plane (mean z -> 0)
  - Align wing-left to origin, wing axis along +x
  - Scale dienophile x to match diene wing length
  - Place dienophile at z=gap, imide side per endo/exo
"""
import os
import sys
import json
import numpy as np
from pathlib import Path

MODEL_ROOT = Path('<HOME>/Esther/agents/spe/campaign/models/mace_anicc')
RUNTIME = MODEL_ROOT / 'runtime' / 'e3nn044'
sys.path.insert(0, str(RUNTIME))

import e3nn
import torch
from ase import Atoms
from mace.calculators import mace_anicc

MODEL_FILE = MODEL_ROOT / 'ani500k_large_CC.model'

def embed_mol(smiles, seed=42):
    from rdkit import Chem
    from rdkit.Chem import AllChem
    mol = Chem.MolFromSmiles(smiles)
    mol = Chem.AddHs(mol)
    res = AllChem.EmbedMolecule(mol, randomSeed=seed)
    assert res == 0
    AllChem.UFFOptimizeMolecule(mol, maxIters=200)
    return mol

def atoms_xyz(mol):
    conf = mol.GetConformer()
    atoms = []
    for at in mol.GetAtoms():
        pos = conf.GetAtomPosition(at.GetIdx())
        atoms.append((at.GetSymbol(), np.array([pos.x, pos.y, pos.z])))
    return atoms

def flat_frame(atoms, wing_idx):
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
    diene_mol = embed_mol('C=CC=CC(=O)NCc1ccccc1')
    diene_raw = atoms_xyz(diene_mol)
    # heavy atoms: indices 0-13 (0-3 diene CH2/CH, 4-13 carbamate+benzyl+phenyl)
    # wing atoms: atom 0 (left CH2) and atom 3 (right CH)
    diene_atoms, diene_len = flat_frame(diene_raw, (0, 3))
    # carbamate: atom 4 (heavy atom index 4 in full mol with H atoms — heavy atoms are 0..13)
    # find carbamate C by looking for O at position (4+1) in heavy_atoms order
    # heavy atom indices: 0 C, 1 C, 2 C, 3 C, 4 C, 5 O, 6 N, 7 C, 8 C, 9 C, 10 C, 11 C, 12 C, 13 C
    # In atoms_xyz, the first 14 atoms should be heavy atoms (AddHs appends Hs at the end)
    heavy_count = sum(1 for sym, _ in diene_atoms if sym != 'H')
    # Actually atoms_xyz includes H; the heavy atoms are first 14 entries (indices 0-13)
    # Carbamate carbonyl C: heavy atom index 4 -> diene_atoms[4]
    carbamate_y = diene_atoms[4][1][1]

    dienophile_mol = embed_mol('O=C1C=CC(=O)N1C')
    p_raw = atoms_xyz(dienophile_mol)
    # dienophile heavy atom order: 0 O, 1 C, 2 CH, 3 CH, 4 C, 5 O, 6 N, 7 CH3
    # wing atoms: atoms 2 and 3 (the two CH in C=C)
    p_atoms, p_len = flat_frame(p_raw, (2, 3))
    # Scale x to diene
    scale_x = diene_len / p_len
    p_scaled = [(sym, np.array([p[0] * scale_x, p[1], p[2]])) for sym, p in p_atoms]
    # Find imide N atom (index 6 heavy)
    N_idx = 6
    N_y = p_scaled[N_idx][1][1]
    # Endo: imide on SAME side as carbamate
    target_sign = np.sign(carbamate_y) if endo else -np.sign(carbamate_y)
    if np.sign(N_y) != target_sign:
        p_scaled = [(sym, np.array([p[0], -p[1], p[2]])) for sym, p in p_scaled]
    # Place at z=gap
    p_placed = [(sym, np.array([p[0], p[1], p[2] + gap])) for sym, p in p_scaled]
    all_atoms = diene_atoms + p_placed
    return all_atoms

def main():
    label = sys.argv[1] if len(sys.argv) > 1 else 'endo'
    endo = (label == 'endo')
    gaps = [3.5, 3.0, 2.5, 2.2, 2.0, 1.8]

    calc = mace_anicc(device='cuda', model_path=str(MODEL_FILE))

    results = []
    for gap in gaps:
        all_atoms = build(endo=endo, gap=gap)
        symbols = [sym for sym, _ in all_atoms]
        positions = np.array([p for _, p in all_atoms])
        atoms = Atoms(symbols=symbols, positions=positions,
                      cell=[100.0, 100.0, 100.0], pbc=False)
        atoms.calc = calc
        E = atoms.get_potential_energy()
        wing_left = np.linalg.norm(positions[0] - positions[len(diene_atoms_dummy) + 2 if False else 0]) if False else 0
        # wing distances: diene wing atoms 0 and 3; dienophile wing atoms at dy+2 and dy+3
        n_diene = sum(1 for _, p in all_atoms[:len(all_atoms)//2 + 1]) if False else 0
        # Just find dienophile offset: index of first dienophile atom
        # diene has 27 atoms (14 heavy + 13 H), dienophile has 13 atoms (8 heavy + 5 H)
        dy = 27  # known: diene with Hs
        wing_left_dist = np.linalg.norm(positions[0] - positions[dy + 2])
        wing_right_dist = np.linalg.norm(positions[3] - positions[dy + 3])
        results.append({'gap': gap, 'E_hartree': float(E),
                       'wing_left': float(wing_left_dist),
                       'wing_right': float(wing_right_dist)})
        print(f'gap={gap:.2f} Å  E={E:.6f} Ha  wing_left={wing_left_dist:.2f}  wing_right={wing_right_dist:.2f}')

    energies = np.array([r['E_hartree'] for r in results])
    ts_idx = int(np.argmax(energies))
    reactant_idx = 0
    ts_E = energies[ts_idx]
    reactant_E = energies[reactant_idx]
    barrier = ts_E - reactant_E
    print(f'\nReactant (gap={gaps[0]:.2f}): E={reactant_E:.6f} Ha')
    print(f'TS approx (gap={gaps[ts_idx]:.2f}): E={ts_E:.6f} Ha')
    print(f'Barrier: {barrier:.6f} Ha = {barrier * 627.5094741:.1f} kcal/mol')

    out = {
        'label': label,
        'gaps': gaps,
        'energies_hartree': [float(e) for e in energies],
        'reactant_gap': float(gaps[0]),
        'reactant_E_hartree': float(reactant_E),
        'ts_gap_approx': float(gaps[ts_idx]),
        'ts_E_hartree': float(ts_E),
        'barrier_hartree': float(barrier),
        'barrier_kcal_mol': float(barrier * 627.5094741),
        'all_results': results,
    }
    with open(f'artifacts/{label}_scan.json', 'w') as f:
        json.dump(out, f, indent=2)
    print('Done')

if __name__ == '__main__':
    main()
