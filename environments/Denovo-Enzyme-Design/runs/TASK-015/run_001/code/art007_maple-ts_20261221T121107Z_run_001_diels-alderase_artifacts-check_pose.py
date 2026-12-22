import numpy as np
import sys

def read_xyz(path):
    with open(path) as f:
        lines = f.read().splitlines()
    n = int(lines[0].strip())
    atoms = []
    for line in lines[2:2+n]:
        parts = line.split()
        atoms.append((parts[0], np.array([float(parts[1]), float(parts[2]), float(parts[3])])))
    return atoms

for label in ['endo', 'exo']:
    atoms = read_xyz(f'artifacts/pose_{label}_reactant.xyz')
    n_diene = 27
    # dienophile starts at index 27; dienophile heavy atoms start at 27 with 8 heavy atoms
    # wing distances: diene wing-left atom 0 vs dienophile left wing
    # dienophile wing atoms are heavy indices 2 and 3 in the dienophile segment
    d_left = np.linalg.norm(atoms[0][1] - atoms[27 + 2][1])
    d_right = np.linalg.norm(atoms[3][1] - atoms[27 + 3][1])
    print(f'{label}: atoms={len(atoms)}, wing_left={d_left:.2f}, wing_right={d_right:.2f}')
    # dienophile composite z
    z_p = np.mean([atoms[27 + i][1][2] for i in range(8)])
    print(f'  dienophile centroid z: {z_p:.2f}')
