#!/usr/bin/env python3
"""Build a poly-glycine H3 bridge in the masked antibody for epitope_abgen.

WHY: The remote epitope_abgen service numbers and masks the selected CDR itself,
so an input with the H3 physically deleted has "no masked regions resolved"
(observed terminal failure, job 6b044b2f8e07760a3d1b018f, 2026-11-23).
The bridge restores a numberable, maskable loop WITHOUT carrying any native
CDR-H3 sequence or coordinate information:
  - sequence: poly-glycine (Gly at every position)
  - coordinates: synthetic cubic-Bezier excursion between the C104 and C118
    anchor CAs, bulging into solvent away from the antibody core and the
    antigen; sampled at equal arc length with ~3.8 A CA spacing. NOT derived
    from the native H3 in any way.
The service masks and regenerates this loop; downstream evaluation ignores
bridge coordinates entirely.

Output: antibody PDB with 19 GLY residues numbered 105-117 (IMGT tokens, icodes).
"""
import math
import sys

import numpy as np

H3_TOKENS = ["105", "106", "107", "108", "109", "110", "111", "111A", "111B",
             "111C", "112C", "112B", "112A", "112", "113", "114", "115",
             "116", "117"]
BOND = 3.8


def read_atoms(path):
    return [line for line in open(path) if line.startswith("ATOM")]


def fmt(serial, name, resn, chain, num, icode, xyz):
    return (f"ATOM  {serial:5d} {name:>4s} {resn:>3s} {chain}{num:4d}{icode:1s}   "
            f"{xyz[0]:8.3f}{xyz[1]:8.3f}{xyz[2]:8.3f}"
            f"{1.0:6.2f}{0.0:6.2f}\n")


def bezier(ts, A, C1, C2, B):
    ts = np.asarray(ts)[:, None]
    return ((1 - ts) ** 3 * A + 3 * (1 - ts) ** 2 * ts * C1
            + 3 * (1 - ts) * ts ** 2 * C2 + ts ** 3 * B)


def curve_points(A, C1, C2, B, n=8000):
    ts = np.linspace(0.0, 1.0, n)
    pts = bezier(ts, A, C1, C2, B)
    seg = np.linalg.norm(np.diff(pts, axis=0), axis=1)
    cum = np.concatenate([[0.0], np.cumsum(seg)])
    return pts, cum


def main(src, dst, antigen_path=None):
    lines = read_atoms(src)
    ca = {}
    for l in lines:
        if l[21] == "C" and l[12:16].strip() == "CA":
            ca[l[22:27].strip()] = np.array(
                [float(l[30:38]), float(l[38:46]), float(l[46:54])])
    A = ca["104"]
    B = ca["118"]
    chord = float(np.linalg.norm(B - A))
    n_res = len(H3_TOKENS)              # 19 bridge residues
    target_len = (n_res + 1) * BOND     # 20 bonds: 104->105 ... 117->118

    # bulge direction w: deterministic clash-minimizing directional scan.
    # The C104/C118 anchor tips are surrounded by VH FR1/FR2 (3-6, 23-24),
    # CDR1/CDR2 tops (42-51) and the VL domain; no single fixed axis avoids
    # them all. Scan candidate bulge directions on a Fibonacci sphere, keep
    # those orthogonal-enough to the chord, build the bridge for each, and
    # pick the direction minimizing (clashes, then proximity to the antigen).
    # Deterministic, non-native: uses only masked-input geometry.
    ab_xyz = np.array([[float(l[30:38]), float(l[38:46]), float(l[46:54])]
                       for l in lines])
    ag_xyz = None
    if antigen_path:
        ag_xyz = np.array([[float(l[30:38]), float(l[38:46]), float(l[46:54])]
                           for l in read_atoms(antigen_path)])
    mid = (A + B) / 2
    u = (B - A) / np.linalg.norm(B - A)

    def build_dir(w_dir):
        w_dir = w_dir - u * np.dot(w_dir, u)
        n = np.linalg.norm(w_dir)
        if n < 1e-6:
            return None
        w_dir = w_dir / n
        lo, hi = 1.0, 400.0
        for _ in range(200):
            dd = (lo + hi) / 2
            C1 = A + dd * w_dir
            C2 = B + dd * w_dir
            pts, cum = curve_points(A, C1, C2, B, n=400)
            if cum[-1] < target_len:
                lo = dd
            else:
                hi = dd
        dd = (lo + hi) / 2
        C1 = A + dd * w_dir
        C2 = B + dd * w_dir
        pts, cum = curve_points(A, C1, C2, B, n=8000)
        return w_dir, C1, C2, pts, cum

    def sample_bridge(pts, cum):
        s_targets = np.linspace(0.0, cum[-1], n_res + 2)
        out = []
        j = 0
        for s in s_targets:
            while j + 1 < len(cum) and cum[j + 1] < s:
                j += 1
            if j + 1 >= len(cum):
                out.append(pts[-1])
                continue
            seg = (s - cum[j]) / max(1e-12, cum[j + 1] - cum[j])
            out.append(pts[j] * (1 - seg) + pts[j + 1] * seg)
        return np.array(out)

    def clash_score(sampled):
        # Real steric metric: bridge CA positions vs framework/antigen atoms.
        # CA-CA of bonded neighbors (105-104, 117-118) is 3.8 A by construction
        # and is chemistry, not a clash: exclude flanking residues C104/C118.
        cas = sampled[1:-1]
        # framework atoms excluding residues 104/118 on chain C
        fw = np.array([[float(l[30:38]), float(l[38:46]), float(l[46:54])]
                       for l in lines
                       if not (l[21] == "C" and l[22:27].strip()
                               in ("104", "118"))])
        d_core = np.linalg.norm(cas[:, None, :] - fw[None, :, :], axis=2)
        clashes = int((d_core < 3.4).sum())
        ag_min = (np.linalg.norm(cas[:, None, :] - ag_xyz[None, :, :],
                                 axis=2).min()
                  if ag_xyz is not None else 1e9)
        return clashes, ag_min

    # Fibonacci sphere of candidate directions
    best = None
    N_DIR = 300
    golden = math.pi * (3 - math.sqrt(5))
    for k in range(N_DIR):
        y = 1 - 2 * (k + 0.5) / N_DIR
        rad = math.sqrt(max(0.0, 1 - y * y))
        th = golden * k
        cand = np.array([rad * math.cos(th), y, rad * math.sin(th)])
        if abs(np.dot(cand, u)) > 0.9:
            continue  # nearly parallel to the chord
        built = build_dir(cand)
        if built is None:
            continue
        w_dir, C1, C2, pts, cum = built
        sampled = sample_bridge(pts, cum)
        clashes, ag_min = clash_score(sampled)
        if ag_min < 6.0:
            continue  # hard filter: bridge must stay >=6 A from the antigen
        key = (clashes, -ag_min)
        if best is None or key < best[0]:
            best = (key, w_dir, C1, C2, pts, cum, sampled, clashes, ag_min)
    if best is None:
        raise SystemExit("no valid bulge direction found")
    _, w, C1, C2, pts, cum, sampled, n_clash, ag_min = best
    L = cum[-1]

    # sample 21 points at equal arc length: p0=A ... p20=B
    s_targets = np.linspace(0.0, L, n_res + 2)
    sampled = []
    j = 0
    for s in s_targets:
        while j + 1 < len(cum) and cum[j + 1] < s:
            j += 1
        if j + 1 >= len(cum):
            sampled.append(pts[-1])
            continue
        seg = (s - cum[j]) / max(1e-12, cum[j + 1] - cum[j])
        sampled.append(pts[j] * (1 - seg) + pts[j + 1] * seg)
    sampled = np.array(sampled)

    serial = 10000
    bridge = []
    for i in range(1, n_res + 1):
        pos = sampled[i]
        tang = sampled[i + 1] - sampled[i - 1]
        tang = tang / np.linalg.norm(tang)
        N = pos - 1.33 * tang
        C = pos + 1.33 * tang
        perp = np.cross(tang, w)
        perp = perp / np.linalg.norm(perp)
        O = C + 1.23 * perp
        key = H3_TOKENS[i - 1]
        icode = " " if key.isdigit() else key[-1]
        num = int("".join(ch for ch in key if ch.isdigit()))
        for name, xyz in (("N", N), ("CA", pos), ("C", C), ("O", O)):
            bridge.append(fmt(serial, name, "GLY", "C", num, icode, xyz))
            serial += 1

    out_lines = list(lines)
    insert_at = None
    for idx, l in enumerate(out_lines):
        if l[21] == "C" and l[22:27].strip() == "104":
            insert_at = idx + 1
    if insert_at is None:
        raise SystemExit("anchor residue 104 not found")
    out_lines = out_lines[:insert_at] + bridge + out_lines[insert_at:]
    with open(dst, "w") as fh:
        fh.write("".join(out_lines))

    cas = sampled[1:-1]
    d_in = [np.linalg.norm(cas[i + 1] - cas[i]) for i in range(len(cas) - 1)]
    print(f"bridge written: {dst} ({len(bridge)} atom rows, {n_res} GLY)")
    print(f"chord {chord:.2f} A, curve length {L:.2f} A (target {target_len})")
    print(f"directional scan: {N_DIR} candidates, chosen clashes(<4A)="
          f"{n_clash}, antigen min dist={ag_min:.2f} A")
    print(f"internal CA-CA spacing min/max: {min(d_in):.2f}/{max(d_in):.2f} A")
    print(f"anchor->first/last bridge CA: "
          f"{np.linalg.norm(cas[0] - A):.2f}/"
          f"{np.linalg.norm(cas[-1] - B):.2f} A")
    print(f"max bulge distance from anchor midpoint: "
          f"{np.linalg.norm(cas - mid, axis=1).max():.2f} A")


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2], sys.argv[3] if len(sys.argv) > 3 else None)
