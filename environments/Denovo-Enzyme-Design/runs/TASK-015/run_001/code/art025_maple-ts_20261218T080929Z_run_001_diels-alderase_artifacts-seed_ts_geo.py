"""Build endo and exo TS-like starting geometries for Diels-Alder on substrate.

Diene plane: xy at z=0, with wing atoms at x=0 and x=4.20, carbamate extending to positive x.
Dienophile: plane at z=gap, with wing CH atoms directly above diene wings (z=gap).
Endo approach: maleimide imide ring (N, carbonyls) points toward the diene interior (toward +y side of dienophile).
Exo approach: maleimide imide ring points away from diene interior (toward -y side of dienophile).

Atom layout (0-13 diene heavy atoms, 14-21 dienophile heavy atoms):
Diene:
  0  CH2 wing left
  1  CH
  2  CH
  3  CH wing right (bearing carbamate)
  4  carbamate carbonyl C
  5  carbamate carbonyl O
  6  carbamate N
  7  CH2 benzyl
  8..13: phenyl ring (optional for TS calculation; kept here as side moiety)

Dienophile (N-methylmaleimide):
  14  CH3 (methyl on N)
  15  N (ring imide)
  16  carbonyl C (ring imide)
  17  carbonyl O (ring imide)
  18  CH wing right
  19  CH wing left
  20  carbonyl C (ring imide)
  21  carbonyl O (ring imide)
"""
import numpy as np

def geom_endo_exo(gap=2.9, endo=True):
    # Diene: planar, s-trans, z=0
    diene = [
        ('C', [ 0.00, 0.00, 0.00]),    # 0 CH2 wing left
        ('C', [ 1.40, 0.00, 0.00]),    # 1 CH
        ('C', [ 2.80, 0.00, 0.00]),    # 2 CH
        ('C', [ 4.20, 0.00, 0.00]),    # 3 CH wing right (bearing carbamate)
        ('C', [ 5.40, 0.00, 0.00]),    # 4 carbamate carbonyl C
        ('O', [ 6.35, 0.00, 0.00]),    # 5 carbamate carbonyl O
        ('N', [ 5.40, 1.10, 0.00]),    # 6 carbamate N
        ('C', [ 5.50, 2.30, 0.00]),    # 7 benzyl CH2
        ('C', [ 6.30, 2.90, 0.00]),    # 8 phenyl C1
        ('C', [ 7.20, 2.30, 0.00]),    # 9 phenyl C2
        ('C', [ 7.20, 1.10, 0.00]),    # 10 phenyl C3
        ('C', [ 6.40, 0.50, 0.00]),    # 11 phenyl C4
        ('C', [ 5.50, 1.10, 0.00]),    # 12 phenyl C5
        ('C', [ 5.45, 2.30, 0.00]),    # 13 phenyl C6
    ]
    # Dienophile: planar, z=gap, with wing CH atoms at x=0 and x=4.20 (above diene wings)
    # Maleimide imide ring: N (atom 15), carbonyl C (atom 16), carbonyl O (atom 17),
    # carbonyl C (atom 20), carbonyl O (atom 21), CH3 (atom 14)
    # wing CH atoms (18, 19) in the plane z=gap, at x=0 and x=4.20 (same as diene wings)
    # Endo: imide ring on the +y side (toward diene interior)
    # Exo: imide ring on the -y side (away from diene interior)
    if endo:
        dienophile = [
            ('C', [ 2.10,  2.60, gap]),   # 14 CH3 on N
            ('N', [ 2.10,  1.90, gap]),   # 15 N (ring imide)
            ('C', [ 2.10,  1.00, gap]),   # 16 carbonyl C (ring imide, wing side)
            ('O', [ 2.10,  0.40, gap]),   # 17 carbonyl O (ring imide)
            ('C', [ 4.20,  0.20, gap]),   # 18 CH wing right (matches diene wing right at x=4.20)
            ('C', [ 0.00,  0.20, gap]),   # 19 CH wing left (matches diene wing left at x=0.00)
            ('C', [ 2.10, -0.90, gap]),   # 20 carbonyl C (ring imide, opposite wing)
            ('O', [ 2.10, -1.50, gap]),   # 21 carbonyl O (ring imide)
        ]
    else:
        dienophile = [
            ('C', [ 2.10, -2.60, gap]),   # 14 CH3 on N
            ('N', [ 2.10, -1.90, gap]),   # 15 N (ring imide)
            ('C', [ 2.10, -1.00, gap]),   # 16 carbonyl C (ring imide, wing side)
            ('O', [ 2.10, -0.40, gap]),   # 17 carbonyl O (ring imide)
            ('C', [ 4.20, -0.20, gap]),   # 18 CH wing right
            ('C', [ 0.00, -0.20, gap]),   # 19 CH wing left
            ('C', [ 2.10,  0.90, gap]),   # 20 carbonyl C (ring imide, opposite wing)
            ('O', [ 2.10,  1.50, gap]),   # 21 carbonyl O (ring imide)
        ]
    return diene, dienophile


if __name__ == '__main__':
    for endo in [True, False]:
        diene, dienophile = geom_endo_exo(endo=endo)
        print(f'endo={endo}: diene {len(diene)} atoms, dienophile {len(dienophile)} atoms')
        # Check distances between diene wings and dienophile wings
        d_wing_left = np.linalg.norm(np.array(diene[0][1]) - np.array(dienophile[5][1]))
        d_wing_right = np.linalg.norm(np.array(diene[3][1]) - np.array(dienophile[4][1]))
        print(f'  wing left distance: {d_wing_left:.2f} Å (target ~2.9)')
        print(f'  wing right distance: {d_wing_right:.2f} Å (target ~2.9)')
