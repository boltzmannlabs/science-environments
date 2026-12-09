#!/usr/bin/env python3
"""Verified WHAM core + synthetic self-test.

Two candidate estimators:
  W1: bound WHAM, Omega_j = sum_i n_ij exp(+beta(U_ij+f_i));
      phi_j = -kT ln(Omega_j / Omega_ref);
      f_i = +kT ln( (1/N_i) sum_j (n_ij/Omega_j) exp(+beta U_ij) )   [sign verified below]
  W2: pooled Boltzmann inversion:
      phi_j = -kT ln( sum_{i: n_ij>0, U_ij<=cUT} (n_ij/N_i) exp(+beta U_ij) ) + C

Self-test (python wham_core.py --test): generates umbrella histograms from a KNOWN
harmonic-well PMF, runs both estimators, reports recovery error on well-sampled bins.
"""
import math
import random
import sys

KB = 8.314462618e-3
T = 300.0
KT = KB * T
BETA = 1.0 / KT


def spring_ij(zj, di, k):
    return 0.5 * k * (zj - di) ** 2


def wham_w1(hists, z, di, k, n_iter=20000, tol=1e-8):
    """Bound WHAM (correct fixed point):
       Omega_j = sum_i n_ij exp(+beta(U_ij+f_i));  phi_j = -kT ln Omega_j (min-anchored);
       Z_i = sum_j exp(-beta(U_ij+phi_j));         f_i = -kT ln Z_i.
    Returns (phi, f, converged, iterations)."""
    nw = len(hists)
    nz = len(z)
    tot = [sum(hists[i][j] for i in range(nw)) for j in range(nz)]
    U = [[spring_ij(z[j], di[i], k) for j in range(nz)] for i in range(nw)]
    f = [0.0] * nw
    phi = [None] * nz
    it = 0
    for it in range(n_iter):
        # --- phi from Omega ---
        omega = [0.0] * nz
        for j in range(nz):
            if tot[j] == 0:
                continue
            s = 0.0
            for i in range(nw):
                if hists[i][j] == 0:
                    continue
                e = BETA * (U[i][j] + f[i])
                if e > 700:
                    e = 700.0
                s += hists[i][j] * math.exp(e)
            omega[j] = s
        sampled = [j for j in range(nz) if omega[j] > 0]
        if not sampled:
            return [None] * nz, f, False, it
        lmin = min(math.log(omega[j]) for j in sampled)
        for j in range(nz):
            phi[j] = None if omega[j] <= 0 else -KT * (math.log(omega[j]) - lmin)
        # --- f from window partition sums Z_i = sum_j exp(-beta(U_ij+phi_j)) ---
        newf = list(f)
        for i in range(nw):
            Z = 0.0
            for j in range(nz):
                if phi[j] is None:
                    continue
                e = -BETA * (U[i][j] + phi[j])
                if e < -700:
                    continue  # underflow -> negligible
                Z += math.exp(e)
            if Z > 0:
                newf[i] = -KT * math.log(Z)
        delta = max(abs(newf[i] - f[i]) for i in range(nw))
        f = newf
        if delta < tol:
            return phi, f, True, it
    return phi, f, False, it


def wham_w2(hists, z, di, k, u_cut_kt=40.0):
    """Pooled Boltzmann inversion with spring-term cutoff."""
    nw = len(hists)
    nz = len(z)
    Ni = [sum(hists[i]) for i in range(nw)]
    phi = [None] * nz
    raw = [0.0] * nz
    for j in range(nz):
        s = 0.0
        for i in range(nw):
            if hists[i][j] == 0 or Ni[i] == 0:
                continue
            u = spring_ij(z[j], di[i], k)
            if u > u_cut_kt * KT:
                continue
            s += (hists[i][j] / Ni[i]) * math.exp(BETA * u)
        raw[j] = s
    sampled = [j for j in range(nz) if raw[j] > 0]
    if not sampled:
        return [None] * nz
    lmin = min(math.log(raw[j]) for j in sampled)
    for j in range(nz):
        phi[j] = None if raw[j] <= 0 else -KT * (math.log(raw[j]) - lmin)
    return phi


def synthetic_test(n_win=10, spacing=0.25, d_start=1.0, k=2000.0, binw=0.02,
                   n_samples=50000, seed=7, noise=False):
    # REALISTIC true PMF: flattened well at 1.6 nm + saturating dissociation ramp
    # (span ~0-50 kJ/mol, like a real unbinding PMF; NOT an unbounded harmonic wall)
    z0, z1 = 0.5, 4.0
    nz = int(round((z1 - z0) / binw)) + 1
    z = [z0 + binw * j for j in range(nz)]

    def phi_of(zz):
        well = 30.0 * ((zz - 1.6) / 0.45) ** 2 * math.exp(-((zz - 1.6) / 1.3) ** 2)
        ramp = 45.0 * (1.0 - math.exp(-max(zz - 1.6, 0.0) / 0.7))
        return well + ramp

    phi_true = [phi_of(zz) for zz in z]
    di = [d_start + spacing * i for i in range(n_win)]

    # expected counts (deterministic)
    hists = []
    for i in range(n_win):
        w = [math.exp(-BETA * (spring_ij(z[j], di[i], k) + phi_true[j])) for j in range(nz)]
        sw = sum(w)
        h = [int(round(n_samples * x / sw)) for x in w]
        hists.append(h)
    if noise:
        import numpy as np
        rng = np.random.default_rng(seed)
        hists = [rng.poisson(np.array(h)).tolist() for h in hists]

    phi1, f1, conv1, it1 = wham_w1(hists, z, di, k)
    phi2 = wham_w2(hists, z, di, k)

    # compare on bins with total counts >= 100 and within true well influence
    tot = [sum(hists[i][j] for i in range(n_win)) for j in range(nz)]
    cmp_js = [j for j in range(nz) if tot[j] >= 100]
    # align offsets: match min of each estimate to min of truth over cmp region
    def err(phi_est):
        if phi_est is None:
            return None
        js = [j for j in cmp_js if phi_est[j] is not None]
        if not js:
            return None
        off = min(phi_true[j] for j in js) - min(phi_est[j] for j in js)
        es = [phi_est[j] + off - phi_true[j] for j in js]
        return {"n_bins": len(js), "rms": math.sqrt(sum(e * e for e in es) / len(es)),
                "max_abs": max(abs(e) for e in es)}
    e1, e2 = err(phi1), err(phi2)
    print(f"synthetic test: n_win={n_win} spacing={spacing} k={k} noise={noise}")
    print(f"  W1 (WHAM):      converged={conv1} iters={it1}  err={e1}")
    print(f"  W2 (pooled BI): err={e2}")
    return e1, e2


if __name__ == "__main__":
    synthetic_test(noise=False)
    synthetic_test(noise=True)