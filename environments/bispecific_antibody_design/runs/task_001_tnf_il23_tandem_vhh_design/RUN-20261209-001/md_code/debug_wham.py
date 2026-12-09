#!/usr/bin/env python3
"""Debug the synthetic WHAM test: print truth vs estimates at key bins."""
import math
import wham_core as W

n_win, spacing, d_start, k, binw, n_samples = 10, 0.25, 1.0, 2000.0, 0.02, 50000
z0, z1 = 0.5, 4.0
nz = int(round((z1 - z0) / binw)) + 1
z = [z0 + binw * j for j in range(nz)]

def phi_of(zz):
    well = 30.0 * ((zz - 1.6) / 0.45) ** 2 * math.exp(-((zz - 1.6) / 1.3) ** 2)
    ramp = 45.0 * (1.0 - math.exp(-max(zz - 1.6, 0.0) / 0.7))
    return well + ramp

phi_true = [phi_of(zz) for zz in z]
di = [d_start + spacing * i for i in range(n_win)]

hists = []
for i in range(n_win):
    w = [math.exp(-W.BETA * (W.spring_ij(z[j], di[i], k) + phi_true[j])) for j in range(nz)]
    sw = sum(w)
    h = [int(round(n_samples * x / sw)) for x in w]
    hists.append(h)

phi1, f1, conv1, it1 = W.wham_w1(hists, z, di, k, n_iter=2000)
phi2 = W.wham_w2(hists, z, di, k)

tot = [sum(hists[i][j] for i in range(n_win)) for j in range(nz)]
print("window counts:", [sum(h) for h in hists])
print("f1 (WHAM):", [round(v, 2) for v in f1], "conv", conv1)
print()
print("  z      tot    phi_true   phi_W1    phi_W2   max_n_i")
for j in range(0, nz, 5):
    if tot[j] == 0 and phi1[j] is None and phi2[j] is None:
        continue
    mx = max(hists[i][j] for i in range(n_win))
    print(f"{z[j]:6.2f} {tot[j]:7d} {phi_true[j]:9.2f} "
          f"{(phi1[j] if phi1[j] is not None else float('nan')):9.2f} "
          f"{(phi2[j] if phi2[j] is not None else float('nan')):9.2f} {mx:8d}")