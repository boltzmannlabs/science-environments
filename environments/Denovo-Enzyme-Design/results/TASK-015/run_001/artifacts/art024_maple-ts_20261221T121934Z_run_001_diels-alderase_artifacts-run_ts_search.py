"""Run dimer TS search for endo and exo pathways using MACE-ANI-CC."""
import os
import sys
import json
import time
import hashlib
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

def read_xyz(path):
    with open(path) as f:
        lines = f.read().splitlines()
    n = int(lines[0].strip())
    symbols, positions = [], []
    for line in lines[2:2+n]:
        parts = line.split()
        if not parts: continue
        symbols.append(parts[0])
        positions.append([float(parts[1]), float(parts[2]), float(parts[3])])
    return symbols, np.array(positions)

def main():
    label = sys.argv[1] if len(sys.argv) > 1 else 'endo'
    pose_path = f'artifacts/pose_{label}_reactant.xyz'
    print(f'Building atoms from {pose_path}')
    symbols, positions = read_xyz(pose_path)
    atoms = Atoms(symbols=symbols, positions=positions,
                  cell=[100.0, 100.0, 100.0], pbc=False)
    print(f'  symbols: {atoms.get_chemical_symbols()}')
    print(f'  positions shape: {atoms.get_positions().shape}')

    print(f'Loading MACE-ANI-CC model from {MODEL_FILE}')
    calc = mace_anicc(device='cuda', model_path=str(MODEL_FILE))
    atoms.calc = calc

    E_reac = atoms.get_potential_energy()
    print(f'Initial potential energy (Hartree): {E_reac:.6f}')

    from ase.mep import DimerControl, MinModeAtoms, MinModeTranslate

    # Setup dimer with displacement toward TS (compress wing atoms)
    d_control = DimerControl(initial_eigenmode_method='displacement',
                            displacement_method='vector',
                            logfile=None,
                            mask=[1] * len(atoms))
    d_atoms = MinModeAtoms(atoms, d_control)
    # Small initial displacement: push dienophile atoms (indices 14+) down toward diene
    n_diene = 8
    n_atoms = len(atoms)
    disp = [[0.0, 0.0, 0.0] for _ in range(n_atoms)]
    for i in range(n_diene, n_atoms):
        disp[i] = [0.0, 0.0, -0.10]  # push down toward diene
    d_atoms.displace(displacement_vector=disp)

    t0 = time.time()
    with MinModeTranslate(d_atoms, trajectory=f'artifacts/{label}_dimer.traj', logfile=None) as dim_rlx:
        try:
            dim_rlx.run(fmax=0.05, steps=100)
        except Exception as e:
            print(f'MinModeTranslate raised: {e}')
    E_ts = d_atoms.get_potential_energy()
    curvature = d_atoms.get_curvature()
    print(f'TS/intermediate potential energy (Hartree): {E_ts:.6f}')
    print(f'  barrier (Hartree): {E_ts - E_reac:.6f}')
    print(f'  barrier (kcal/mol): {(E_ts - E_reac) * 627.5094741:.3f}')
    print(f'  curvature: {curvature:.6f}')

    ts_path = f'artifacts/pose_{label}_ts.xyz'
    with open(ts_path, 'w') as f:
        syms = d_atoms.get_chemical_symbols()
        f.write(f'{len(syms)}\n')
        f.write(f'{label} TS candidate\n')
        for s, p in zip(syms, d_atoms.get_positions()):
            f.write(f'{s} {p[0]:.6f} {p[1]:.6f} {p[2]:.6f}\n')

    # Extract wing distances (diene atoms 0 and 3, dienophile atoms 14+5=19 and 14+4=18)
    wing_left_dist = float(np.linalg.norm(d_atoms.get_positions()[0] - d_atoms.get_positions()[8 + 5]))
    wing_right_dist = float(np.linalg.norm(d_atoms.get_positions()[3] - d_atoms.get_positions()[8 + 4]))

    out = {
        'label': label,
        'E_reactant_hartree': float(E_reac),
        'E_ts_hartree': float(E_ts),
        'barrier_hartree': float(E_ts - E_reac),
        'barrier_kcal_mol': float((E_ts - E_reac) * 627.5094741),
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
