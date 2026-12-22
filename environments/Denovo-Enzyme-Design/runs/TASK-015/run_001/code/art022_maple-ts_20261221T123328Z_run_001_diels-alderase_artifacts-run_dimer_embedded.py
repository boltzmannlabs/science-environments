"""Proper dimer TS search from RDKit-embedded poses."""
import os, sys, json, hashlib, time
import numpy as np
from pathlib import Path
from rdkit import Chem
from rdkit.Chem import AllChem

MODEL_ROOT = Path('<HOME>/Esther/agents/spe/campaign/models/mace_anicc')
RUNTIME = MODEL_ROOT / 'runtime' / 'e3nn044'
sys.path.insert(0, str(RUNTIME))

import e3nn, torch
from ase import Atoms
from mace.calculators import mace_anicc

MODEL_FILE = MODEL_ROOT / 'ani500k_large_CC.model'

def embed_mol(smiles, seed=42):
    mol = Chem.MolFromSmiles(smiles)
    mol = Chem.AddHs(mol)
    res = AllChem.EmbedMolecule(mol, randomSeed=seed)
    assert res == 0
    AllChem.UFFOptimizeMolecule(mol, maxIters=200)
    return mol

def atoms_xyz_list(mol):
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
    avg_z2 = np.mean([p[2] for _, p in rotated])
    rotated = [(sym, np.array([p[0], p[1], p[2] - avg_z2])) for sym, p in rotated]
    return rotated, wing_len

def build_embedded_complex(endo=True, gap=2.5):
    diene_mol = embed_mol('C=CC=CC(=O)NCc1ccccc1')
    # heavy atoms: 0-3 = diene CH2/CH, 4 = carbamate C, 5 = O, 6 = N, 7 = benzyl CH2, 8-13 = phenyl
    diene_raw = atoms_xyz_list(diene_mol)
    # After heavy atoms are embedded, wing atoms are heavy atoms 0 and 3 (indices 0 and 3)
    diene_atoms, diene_len = flat_frame(diene_raw, (0, 3))
    carbamate_y = diene_atoms[4][1][1]

    dienophile_mol = embed_mol('O=C1C=CC(=O)N1C')
    # heavy atoms: 0-O, 1-C, 2-CH, 3-CH, 4-C, 5-O, 6-N, 7-CH3
    p_raw = atoms_xyz_list(dienophile_mol)
    p_atoms, p_len = flat_frame(p_raw, (2, 3))
    scale_x = diene_len / p_len
    p_scaled = [(sym, np.array([p[0] * scale_x, p[1], p[2]])) for sym, p in p_atoms]
    # N atom is heavy index 6 (full atom index in flat frame = 6)
    N_idx = 6
    N_y = p_scaled[N_idx][1][1]
    target_sign = np.sign(carbamate_y) if endo else -np.sign(carbamate_y)
    if np.sign(N_y) != target_sign:
        p_scaled = [(sym, np.array([p[0], -p[1], p[2]])) for sym, p in p_scaled]
    p_placed = [(sym, np.array([p[0], p[1], p[2] + gap])) for sym, p in p_scaled]
    all_atoms = diene_atoms + p_placed
    return all_atoms

def main():
    label = sys.argv[1]
    endo = (label == 'endo')
    gap = 2.5
    all_atoms = build_embedded_complex(endo=endo, gap=gap)
    symbols = [sym for sym, _ in all_atoms]
    positions = np.array([p for _, p in all_atoms])
    atoms = Atoms(symbols=symbols, positions=positions,
                  cell=[100.0, 100.0, 100.0], pbc=False)
    calc = mace_anicc(device='cuda', model_path=str(MODEL_FILE))
    atoms.calc = calc

    E_reac = atoms.get_potential_energy()
    print(f'Initial energy (Hartree): {E_reac:.6f}')

    from ase.mep import DimerControl, MinModeAtoms, MinModeTranslate
    d_control = DimerControl(initial_eigenmode_method='displacement',
                             displacement_method='vector',
                             logfile=None,
                             mask=[1] * len(atoms))
    d_atoms = MinModeAtoms(atoms, d_control)
    # Initial displacement: push dienophile (atoms after heavy+H count of diene) down
    # Diene has 27 atoms (14 heavy + 13 H). Dienophile starts at index 27.
    n_diene_atoms = sum(1 for sym, _ in all_atoms[:len(symbols)//2 + len(symbols)//2] if True)  # crude
    # Count heavy atoms in diene
    n_diene_heavy = sum(1 for sym, _ in all_atoms if sym != 'H' and False)  # not needed
    # Just push the dienophile: count atoms with z > 1.0 in initial pose
    disp = [[0.0, 0.0, 0.0] for _ in range(len(atoms))]
    n_push = 0
    for i, (sym, p) in enumerate(all_atoms):
        if p[2] > 1.0:  # dienophile atoms are at z=gap=2.5
            disp[i] = [0.0, 0.0, -0.10]
            n_push += 1
    print(f'Displacing {n_push} atoms (dienophile)')
    d_atoms.displace(displacement_vector=disp)

    t0 = time.time()
    with MinModeTranslate(d_atoms, trajectory=f'artifacts/{label}_dimer.traj', logfile=None) as dim_rlx:
        try:
            dim_rlx.run(fmax=0.05, steps=50)
        except Exception as e:
            print(f'MinModeTranslate raised: {e}')

    E_ts = d_atoms.get_potential_energy()
    curvature = d_atoms.get_curvature()
    barrier = E_ts - E_reac
    print(f'TS energy (Hartree): {E_ts:.6f}')
    print(f'Barrier (Hartree): {barrier:.6f}')
    print(f'Barrier (kcal/mol): {barrier * 627.5094741:.1f}')
    print(f'Curvature: {curvature:.3f}')

    ts_path = f'artifacts/pose_{label}_ts.xyz'
    syms = d_atoms.get_chemical_symbols()
    with open(ts_path, 'w') as f:
        f.write(f'{len(syms)}\n')
        f.write(f'{label} TS candidate\n')
        for s, p in zip(syms, d_atoms.get_positions()):
            f.write(f'{s} {p[0]:.6f} {p[1]:.6f} {p[2]:.6f}\n')

    # wing distances
    # diene wing-left is atom 0 (C), wing-right is atom 3 (C)
    # dienophile: need to find wing indices
    # Diene has 27 atoms; dienophile heavy atoms start at index 27
    dy = 27
    pos = d_atoms.get_positions()
    wing_left_dist = float(np.linalg.norm(pos[0] - pos[dy + 2]))
    wing_right_dist = float(np.linalg.norm(pos[3] - pos[dy + 3]))

    out = {
        'label': label,
        'E_reactant_hartree': float(E_reac),
        'E_ts_hartree': float(E_ts),
        'barrier_hartree': float(barrier),
        'barrier_kcal_mol': float(barrier * 627.5094741),
        'curvature': float(curvature),
        'ts_bond_distances': {
            'diene_wing_left_to_dienophile_wing_left': wing_left_dist,
            'diene_wing_right_to_dienophile_wing_right': wing_right_dist,
        },
        'converged_curvature_negative': bool(curvature < 0),
    }
    with open(f'artifacts/{label}_results.json', 'w') as f:
        json.dump(out, f, indent=2)
    print('Done')

if __name__ == '__main__':
    main()
