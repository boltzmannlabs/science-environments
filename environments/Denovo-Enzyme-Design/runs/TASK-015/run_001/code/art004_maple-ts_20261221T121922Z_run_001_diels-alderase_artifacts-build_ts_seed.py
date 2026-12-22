"""Build idealized planar endo/exo TS-start poses.

Diene in xy plane (z=0), wing-left at (0,0,0), wing-right at (wing_len,0,0).
Dienophile in parallel plane at z=gap, wings aligned with diene wings.
Endo: imide ring on +y side of dienophile (same side as diene's carbamate-bearing wing-right region).
Exo: imide ring on -y side.

Idealized geometry (heavy atoms):
  Diene:  C0(wing-left) - C1 - C2 - C3(wing-right)  flat chain, wing_len = 4.20 Å
          C0 to C3: 3 bonds, each ~1.40 Å (C=C-C=C)
  Carbamate: C3-C4(=O5)-N6-C7(benzyl)  - shown for completeness but trimmed if needed
  Dienophile: wing-left CH (x=0) - wing-right CH (x=wing_len) at z=gap
              imide ring: N (center x=wing_len/2), carbonyl C's and O's on +y or -y side
"""
import numpy as np

def build(endo=True, gap=2.5):
    wing_len = 3.98  # wing-to-wing distance (1,3 relationship)
    bonds = wing_len / 3.0  # per-bond spacing for 3-atom chain from wing-left to wing-right
    # Diene (flat in xy, z=0)
    diene = []
    # wing-left CH2 (atom 0)
    diene.append(('C', np.array([0.0, 0.0, 0.0])))
    # atom 1 (CH)
    diene.append(('C', np.array([bonds, 0.0, 0.0])))
    # atom 2 (CH)
    diene.append(('C', np.array([2*bonds, 0.0, 0.0])))
    # wing-right CH (atom 3, bears carbamate)
    diene.append(('C', np.array([wing_len, 0.0, 0.0])))
    # carbamate carbonyl C (atom 4)
    diene.append(('C', np.array([wing_len + 1.40, 0.0, 0.0])))
    # carbamate carbonyl O (atom 5)
    diene.append(('O', np.array([wing_len + 1.40, 1.30, 0.0])))
    # carbamate N (atom 6)
    diene.append(('N', np.array([wing_len + 2.80, 0.0, 0.0])))
    # benzyl CH2 (atom 7)
    diene.append(('C', np.array([wing_len + 3.60, -1.30, 0.0])))
    # Benzyl CH2 at atom 7 is the terminal group (phenyl omitted — unused in TS search)

    # Dienophile (flat in xy, z=gap)
    dienophile = []
    # wing-left CH (atom 2 in original, but for our layout we renumber)
    # Let's renumber: 0=CH3, 1=N, 2=carbonylC, 3=carbonylO, 4=CH wing-right, 5=CH wing-left, 6=carbonylC, 7=carbonylO
    # wing positions: left wing at (0, 0, gap), right wing at (wing_len, 0, gap)
    # Maleimide ring:
    # N center at (wing_len/2, +y_side, gap)
    # wing-left at (0,0,gap), wing-right at (wing_len,0,gap)
    # carbonyl C's at (wing_len/2 ± 0.7, y_side + 1.0, gap)
    # N at (wing_len/2, y_side + 1.6, gap)
    # CH3 at (wing_len/2, y_side + 2.7, gap)
    # carbonyl O's at (wing_len/2 ± 0.7, y_side + 1.8, gap)
    # Wing-left CH at (0, 0, gap), wing-right CH at (wing_len, 0, gap)
    if endo:
        y_side = +1.8  # imide on +y side (same side as carbamate in diene)
    else:
        y_side = -1.8

    dienophile.append(('C', np.array([wing_len/2, y_side + 2.6, gap])))       # CH3 on N
    dienophile.append(('N', np.array([wing_len/2, y_side + 1.7, gap])))       # N
    dienophile.append(('C', np.array([wing_len/2 - 0.75, y_side + 1.0, gap]))) # carbonyl C (left)
    dienophile.append(('O', np.array([wing_len/2 - 0.75, y_side + 0.3, gap])))  # carbonyl O (left)
    dienophile.append(('C', np.array([wing_len, 0.0, gap])))                  # wing-right CH
    dienophile.append(('C', np.array([0.0, 0.0, gap])))                       # wing-left CH
    dienophile.append(('C', np.array([wing_len/2 + 0.75, y_side + 1.0, gap]))) # carbonyl C (right)
    dienophile.append(('O', np.array([wing_len/2 + 0.75, y_side + 0.3, gap]))) # carbonyl O (right)

    all_atoms = diene + dienophile
    label = 'endo' if endo else 'exo'
    path = f'artifacts/pose_{label}_reactant.xyz'
    with open(path, 'w') as f:
        f.write(f'{len(all_atoms)}\n')
        f.write(f'{label} TS seed\n')
        for sym, p in all_atoms:
            f.write(f'{sym} {p[0]:.6f} {p[1]:.6f} {p[2]:.6f}\n')
    # Wing distances
    d_wing_left = np.linalg.norm(all_atoms[0][1] - all_atoms[len(diene) + 5][1])
    d_wing_right = np.linalg.norm(all_atoms[3][1] - all_atoms[len(diene) + 4][1])
    print(f'{label}: {len(all_atoms)} heavy atoms (diene {len(diene)}, dienophile {len(dienophile)})')
    print(f'  wing_len: {wing_len:.2f}, gap: {gap}')
    print(f'  wing-left dist: {d_wing_left:.2f} Å, wing-right dist: {d_wing_right:.2f} Å')
    return all_atoms

if __name__ == '__main__':
    import sys
    endo = (len(sys.argv) < 2) or (sys.argv[1] != 'exo')
    build(endo=endo, gap=2.5)
