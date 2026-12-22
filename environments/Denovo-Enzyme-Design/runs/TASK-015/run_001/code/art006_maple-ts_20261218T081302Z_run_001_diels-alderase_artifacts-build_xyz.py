"""Build xyz files for endo and exo TS starting poses."""
import numpy as np
import os

# Reuse the geom_endo_exo function from artifacts/seed_TS_geo.py
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from seed_TS_geo import geom_endo_exo

def atoms_to_xyz(atoms, path):
    """Write xyz with heavy atoms only (MACE will add Hs via its default)."""
    symbols = []
    positions = []
    for sym, pos in atoms:
        symbols.append(sym)
        positions.append(pos)
    with open(path, 'w') as f:
        f.write(f'{len(symbols)}\n')
        f.write('3-line comment\n')
        for sym, pos in zip(symbols, positions):
            f.write(f'{sym} {pos[0]:.6f} {pos[1]:.6f} {pos[2]:.6f}\n')

if __name__ == '__main__':
    for endo in [True, False]:
        diene, dienophile = geom_endo_exo(gap=2.9, endo=endo)
        # Determine chirality: endo dienophile points "down" toward diene interior.
        # Wing-CH atoms match x=0 (left) and x=4.20 (right) in both cases; imide ring
        # is on +y side of dienophile for endo, -y side for exo.
        # The diene carbamate extends toward +x (away from diene center).
        # For consistency, drop the phenyl ring (atoms 8-13) since it contributes no
        # chemistry to the TS; keep atoms 0-7 (diene + carbamate + CH2).
        atoms = diene[:8] + dienophile
        label = 'endo' if endo else 'exo'
        path = f'artifacts/pose_{label}_reactant.xyz'
        atoms_to_xyz(atoms, path)
        print(f'Wrote {path} ({len(atoms)} heavy atoms)')
        # Quick check
        for i, (sym, pos) in enumerate(atoms):
            print(f'  {i} {sym} ({pos[0]:.2f}, {pos[1]:.2f}, {pos[2]:.2f})')
