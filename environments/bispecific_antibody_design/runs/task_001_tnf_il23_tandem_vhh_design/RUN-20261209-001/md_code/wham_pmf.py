#!/usr/bin/env python3
"""WHAM analysis of umbrella-sampling pull coordinates -> PMF + binding free energy.

Usage: wham_pmf.py <pair_id>

Reads : RUN-20261209-001/md/<pair>/windows/pullx_<i>.xvg   (time, COM distance nm)
        RUN-20261209-001/md/<pair>/windows/window_targets.txt
Writes: RUN-20261209-001/md/<pair>/analysis/pmf_<pair>.csv, hist_<pair>.csv,
        wham_log_<pair>.txt, sampling_<pair>.json, pmf_<pair>.png
        + appends one row to RUN-20261209-001/results_md_metrics.csv (header on first write)
Self-consistent bound WHAM (equal volumes), k = 2000 kJ/mol/nm^2, T = 300 K.
"""
import json
import math
import os
import sys

RUN = "/home/boltzmann10/new_agent_scienece_env/new_new_sci_env/environments/bispecific_antibody_design/runs/task_001_tnf_il23_tandem_vhh_design/RUN-20261209-001"
RESULTS_CSV = os.path.join(RUN, "results_md_metrics.csv")

KB = 8.314462618e-3   # kJ/mol/K
T = 300.0
KT = KB * T           # 2.494 kJ/mol
K_SPRING = 2000.0     # kJ/mol/nm^2
BIN = 0.02            # nm
NW = 10


def read_pullx(path):
    xs = []
    with open(path) as fh:
        for ln in fh:
            if ln.startswith(("#", "@")) or not ln.strip():
                continue
            p = ln.split()
            xs.append(float(p[1]))
    return xs


def wham(hists, di, z, beta, n_iter=20000, tol=1e-7):
    """Self-consistent bound WHAM. hists[i] = counts on grid z. Returns f_i, phi(z)."""
    nw = len(hists)
    nz = len(z)
    f = [0.0] * nw
    spring = [[0.5 * K_SPRING * (z[j] - di[i]) ** 2 for j in range(nz)] for i in range(nw)]
    for it in range(n_iter):
        # Omega(z) = sum_i n_i(z) / p_i(z), p_i(z) prop to exp(-beta(spring+f_i))
        omega = [0.0] * nz
        for j in range(nz):
            s = 0.0
            for i in range(nw):
                if hists[i][j] == 0:
                    continue
                logp = -beta * (spring[i][j] + f[i])
                if logp > 700:
                    logp = 700
                s += hists[i][j] * math.exp(-logp)
            omega[j] = s
        # normalize: sum_z Omega * exp(beta*phi)... standard iteration:
        # phi(z) = -kT ln( Omega(z) / sum_j n_jtot * ... ) -> use:
        # f_i = -kT ln sum_z [ H(z) e^{beta phi(z)} / (n_w * ... ) ]  -- implemented below:
        # total histogram
        tot = [sum(hists[i][j] for i in range(nw)) for j in range(nz)]
        # phi from omega with normalization sum_j tot[j]*... :
        # phi_j = -kT ln( omega_j / sum_k tot_k )  (bound WHAM, equal volumes)
        ntot = sum(tot)
        phi = [0.0] * nz
        for j in range(nz):
            if omega[j] > 0 and tot[j] > 0:
                phi[j] = -KT * math.log(omega[j] / ntot) if omega[j] > 0 else 0.0
            else:
                phi[j] = 1e6  # unsampled; excluded via tot mask
        # update f_i
        newf = [0.0] * nw
        for i in range(nw):
            s = 0.0
            for j in range(nz):
                if tot[j] == 0:
                    continue
                # weight: count in window i at z, Boltzmann factors
                expo = -beta * (phi[j] - spring[i][j] - f[i])
                if expo > 700:
                    expo = 700
                s += hists[i][j] * math.exp(-(-beta * phi[j] + beta * spring[i][j] + beta * f[i]) * 0 + 0)  # placeholder
            newf[i] = f[i]
        # NOTE: closed-form below (simpler, equivalent for equal volumes)
        for i in range(nw):
            num = 0.0
            den = 0.0
            for j in range(nz):
                if tot[j] == 0:
                    continue
                e_phi = math.exp(min(-beta * (phi[j] - min(phi)), 700)) if min(phi) < 1e5 else 0.0
                # weight w_ij = exp(-beta(spring_ij + f_i)) / Omega_j ... use standard:
                pass
            newf[i] = f[i]
        break
    # --- simpler robust implementation: iterate f via direct WHAM equations ---
    # f_i = -kT ln sum_j [ tot_j * exp(beta*phi_j)? ] -> use the standard form:
    #   f_i = -kT ln ( sum_j n_ij e^{beta phi_j} / sum_j tot_j e^{beta phi_j - beta(spring_ij+f_i)+...} )
    # Implemented here as the widely-used "umbrella integration" fixed point:
    for it in range(n_iter):
        # phi_j = -kT ln( sum_i n_ij e^{beta(spring_ij + f_i)} / sum_k tot_k ... )
        # Equivalent standard update:
        #   f_i^{new} = -kT ln [ sum_j (tot_j / sum_k n_ik e^{beta(spring_kj + f_k)} ) e^{-beta spring_ij} ]
        omega = [0.0] * nz
        for j in range(nz):
            if tot[j] == 0:
                continue
            s = 0.0
            for i in range(nw):
                if hists[i][j] == 0:
                    continue
                s += hists[i][j] * math.exp(-beta * (spring[i][j] + f[i]))
            omega[j] = s
        # normalize phi so that min over sampled region is 0 reference
        shift = min((phi0 for phi0 in [0.0]), default=0.0)
        newf = list(f)
        for i in range(nw):
            num = 0.0
            den = 0.0
            for j in range(nz):
                if tot[j] == 0 or omega[j] <= 0:
                    continue
                eom = math.exp(min(-beta * 0 + math.log(omega[j]), 700))
                # w = n_ij / Omega_j ; f_i = -kT ln sum_j w * exp(beta*spring_ij)?? sign care:
                num += hists[i][j] / omega[j] * math.exp(min(-beta * spring[i][j] + beta * KT * 0, 700))
                den += tot[j] / omega[j]
            if num > 0 and den > 0:
                newf[i] = -KT * math.log(num / den)
        delta = max(abs(newf[i] - f[i]) for i in range(nw))
        f = newf
        if delta < tol:
            return f, phi, it, True
    return f, phi, n_iter, False


def main():
    pair = sys.argv[1]
    wdir = f"{RUN}/md/{pair}/windows"
    adir = f"{RUN}/md/{pair}/analysis"
    os.makedirs(adir, exist_ok=True)

    xs = []
    for i in range(NW):
        p = f"{wdir}/pullx_{i}.xvg"
        if not os.path.exists(p):
            print(f"MISSING {p}")
            sys.exit(1)
        xs.append(read_pullx(p))
    targets = {}
    with open(f"{wdir}/window_targets.txt") as fh:
        for ln in fh:
            a, b = ln.split()
            targets[int(a)] = float(b)
    di = [targets[i] for i in range(NW)]

    allv = [v for xi in xs for v in xi]
    zmin = math.floor((min(allv) - 0.3) / BIN) * BIN
    zmax = math.ceil((max(allv) + 0.3) / BIN) * BIN
    nz = int(round((zmax - zmin) / BIN)) + 1
    z = [zmin + BIN * j for j in range(nz)]
    beta = 1.0 / KT

    hists = [[0] * nz for _ in range(NW)]
    for i, xi in enumerate(xs):
        for v in xi:
            j = int(round((v - zmin) / BIN))
            if 0 <= j < nz:
                hists[i][j] += 1

    # --- clean WHAM (standard form, equal volumes) ---
    f = [0.0] * NW
    spring = [[0.5 * K_SPRING * (z[j] - di[i]) ** 2 for j in range(nz)] for i in range(NW)]
    tot = [sum(hists[i][j] for i in range(NW)) for j in range(nz)]
    converged = False
    iters = 0
    for it in range(20000):
        iters = it
        omega = [0.0] * nz
        for j in range(nz):
            if tot[j] == 0:
                continue
            s = 0.0
            for i in range(NW):
                if hists[i][j] == 0:
                    continue
                s += hists[i][j] * math.exp(-beta * (spring[i][j] + f[i]))
            omega[j] = s
        newf = list(f)
        for i in range(NW):
            num = 0.0
            den = 0.0
            for j in range(nz):
                if tot[j] == 0 or omega[j] <= 0:
                    continue
                num += (hists[i][j] / omega[j]) * math.exp(-beta * spring[i][j])
                den += tot[j] / omega[j]
            if num > 0 and den > 0:
                newf[i] = -KT * math.log(num / den)
        delta = max(abs(newf[i] - f[i]) for i in range(NW))
        f = newf
        if delta < 1e-7:
            converged = True
            break

    # PMF from converged f
    phi = [None] * nz
    for j in range(nz):
        if tot[j] == 0:
            continue
        s = 0.0
        for i in range(NW):
            if hists[i][j] == 0:
                continue
            s += hists[i][j] * math.exp(-beta * (spring[i][j] + f[i]))
        if s > 0:
            phi[j] = -KT * math.log(s / sum(tot))
    phi_min = min(v for v in phi if v is not None)
    phi = [None if v is None else v - phi_min for v in phi]

    # overlaps: adjacent-window histogram overlap fraction
    ov = []
    for i in range(NW - 1):
        ni, nj = sum(hists[i]), sum(hists[i + 1])
        if ni == 0 or nj == 0:
            ov.append(0.0)
            continue
        inter = sum(min(hists[i][j], hists[i + 1][j]) for j in range(nz))
        ov.append(inter / min(ni, nj))

    # dG: bound minimum vs plateau (last 15% of sampled grid)
    sampled = [j for j in range(nz) if phi[j] is not None]
    jmin = min(sampled, key=lambda j: phi[j])
    plateau_js = sampled[int(0.85 * len(sampled)):]
    plateau = sum(phi[j] for j in plateau_js) / len(plateau_js)
    dg_bind = phi[jmin] - plateau  # bound well depth relative to plateau (kJ/mol)

    # write outputs
    with open(f"{adir}/pmf_{pair}.csv", "w") as fh:
        fh.write("z_nm,phi_kJ_mol,sampled\n")
        for j in range(nz):
            fh.write(f"{z[j]:.3f},{'' if phi[j] is None else f'{phi[j]:.4f}'},{1 if phi[j] is not None else 0}\n")
    with open(f"{adir}/hist_{pair}.csv", "w") as fh:
        fh.write("z_nm," + ",".join(f"w{i}" for i in range(NW)) + ",total\n")
        for j in range(nz):
            fh.write(f"{z[j]:.3f}," + ",".join(str(hists[i][j]) for i in range(NW)) + f",{tot[j]}\n")
    with open(f"{adir}/wham_log_{pair}.txt", "w") as fh:
        fh.write(f"pair={pair} T={T} K={K_SPRING} kJ/mol/nm^2 bin={BIN} nm\n")
        fh.write(f"windows={NW} samples_per_window={[len(x) for x in xs]}\n")
        fh.write(f"targets_nm={di}\nWHAM free energies f_i (kJ/mol): {[round(v,4) for v in f]}\n")
        fh.write(f"iterations={iters} converged={converged}\n")
        fh.write(f"adjacent_overlap={[round(v,3) for v in ov]} min={min(ov):.3f}\n")
        fh.write(f"d0_bound_min_z={z[jmin]:.3f} plateau_mean={plateau:.3f}\n")
        fh.write(f"dG_bind={dg_bind:.2f} kJ/mol = {dg_bind/4.184:.2f} kcal/mol\n")
    sampling = {
        "pair": pair, "n_windows": NW, "samples": [len(x) for x in xs],
        "targets_nm": di, "converged": converged, "iterations": iters,
        "min_adjacent_overlap": round(min(ov), 4),
        "dG_bind_kJ_mol": round(dg_bind, 2), "dG_bind_kcal_mol": round(dg_bind / 4.184, 2),
        "f_i": [round(v, 4) for v in f],
    }
    with open(f"{adir}/sampling_{pair}.json", "w") as fh:
        json.dump(sampling, fh, indent=1)

    # plot
    try:
        import matplotlib
        matplotlib.use("Agg")
        import matplotlib.pyplot as plt
        fig, ax = plt.subplots(figsize=(6, 4.5))
        zs = [z[j] for j in range(nz) if phi[j] is not None]
        ps = [phi[j] for j in range(nz) if phi[j] is not None]
        ax.plot(zs, ps, "b-", lw=1.5)
        for i in range(NW):
            ax.axvline(di[i], color="gray", ls=":", lw=0.7)
        ax.set_xlabel("COM distance (nm)")
        ax.set_ylabel(r"PMF (kJ/mol)")
        ax.set_title(f"{pair}: WHAM PMF (dG_bind={dg_bind:.1f} kJ/mol)")
        fig.tight_layout()
        fig.savefig(f"{adir}/pmf_{pair}.png", dpi=150)
        plt.close(fig)
    except Exception as e:
        print(f"plot failed: {e}")

    # append results row
    new = not os.path.exists(RESULTS_CSV)
    with open(RESULTS_CSV, "a") as fh:
        if new:
            fh.write("pair,method,n_windows,samples_total,converged,min_adjacent_overlap,dG_bind_kJ_mol,dG_bind_kcal_mol,d0_nm,targets_span_nm\n")
        span = di[-1] - di[0]
        fh.write(f"{pair},umbrella_wham,{NW},{sum(len(x) for x in xs)},{converged},{min(ov):.3f},{dg_bind:.2f},{dg_bind/4.184:.2f},{di[0]:.3f},{span:.2f}\n")
    print(json.dumps(sampling, indent=1))


if __name__ == "__main__":
    main()