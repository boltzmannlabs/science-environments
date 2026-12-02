#!/usr/bin/env python3
"""Build a compact poly-glycine H3 placeholder loop (v2) for epitope_abgen.

WHY A PLACEHOLDER: The remote epitope_abgen service numbers and masks the
selected CDR itself, so an input with the H3 physically deleted fails at
preprocessing ("no masked regions resolved", job 6b044b2f8e07760a3d1b018f,
2026-11-23). The placeholder restores a numberable, maskable loop.

NON-NATIVE GUARANTEE: sequence is poly-glycine; coordinates come from a
deterministic geometric construction seeded ONLY by masked-input anchor
geometry (C104/C118 CAs and the framework environment). No native H3
sequence, coordinate, or contact information is read or used. The service
masks and regenerates this loop; downstream evaluation ignores placeholder
coordinates entirely.

GEOMETRY (v2): 19 residues at 3.8 A CA spacing between anchors 5.78 A apart
requires the chain to FOLD. Candidate shapes are cubic Bezier paths from
C104 CA to C118 CA whose control points lie along +/-w:
  - S-shape: C1 = A + d*w, C2 = B - d*w  (folds out and back)
  - hairpin: C1 = A + d*w, C2 = B + d*w  (single bulge)
Control distance d is bisected so the curve length is exactly 20*3.8 A.
The bulge direction w is scanned on a Fibonacci sphere; each candidate is
scored by a FULL-ATOM nonbonded clash test (N/CA/C/O per residue, <2.2 A)
against every framework atom with only bonded-neighbor exclusions
(105-104, 117-118 peptide bonds), plus a >=6 A antigen-distance filter.
Only a zero-clash, antigen-clear candidate is written; otherwise the gate
fails and nothing is emitted (prior failed attempts are retained).
"""
import math
import sys

import numpy as np

H3_TOKENS = ["105", "106", "107", "108", "109", "110", "111", "111A", "111B",
             "111C", "112C", "112B", "112A", "112", "113", "114", "115",
             "116", "117"]
BOND = 3.8
CLASH_CUT = 2.2
AG_MIN_CUT = 6.0
N_RES = len(H3_TOKENS)


def read_atoms(path):
    return [line for line in open(path) if line.startswith("ATOM")]


def fmt(serial, name, resn, chain, num, icode, xyz):
    return (f"ATOM  {serial:5d} {name:>4s} {resn:>3s} {chain}{num:4d}{icode:1s}   "
            f"{xyz[0]:8.3f}{xyz[1]:8.3f}{xyz[2]:8.3f}"
            f"{1.0:6.2f}{0.0:6.2f}\n")


def curve_points(A, C1, C2, B, n=2000):
    ts = np.linspace(0.0, 1.0, n)[:, None]
    pts = ((1 - ts) ** 3 * A + 3 * (1 - ts) ** 2 * ts * C1
           + 3 * (1 - ts) * ts ** 2 * C2 + ts ** 3 * B)
    seg = np.linalg.norm(np.diff(pts, axis=0), axis=1)
    cum = np.concatenate([[0.0], np.cumsum(seg)])
    return pts, cum


def solve_d(A, B, w, sign, target_len):
    """Bisect control distance so curve length == target_len."""
    lo, hi = 0.5, 300.0
    for _ in range(200):
        d = (lo + hi) / 2
        C1 = A + d * w
        C2 = B + sign * d * w
        _, cum = curve_points(A, C1, C2, B, n=400)
        if cum[-1] < target_len:
            lo = d
        else:
            hi = d
    d = (lo + hi) / 2
    return A + d * w, B + sign * d * w, d


def sample_equal(pts, cum, n_points):
    s_targets = np.linspace(0.0, cum[-1], n_points)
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


def build_atoms(cas, w):
    atoms = []
    for i, pos in enumerate(cas):
        tang = cas[min(i + 1, N_RES - 1)] - cas[max(i - 1, 0)]
        tang = tang / np.linalg.norm(tang)
        perp = np.cross(tang, w)
        perp = perp / np.linalg.norm(perp)
        N = pos - 1.33 * tang
        C = pos + 1.33 * tang
        O = C + 1.23 * perp
        for name, xyz in (("N", N), ("CA", pos), ("C", C), ("O", O)):
            atoms.append((H3_TOKENS[i], name, xyz))
    return atoms


def nonbonded_clashes(atoms, env):
    """Full-atom clash test vs framework. Only justified bonded-neighbor
    contacts are excluded: residue 105 vs flank 104, residue 117 vs flank 118.
    Whole flanking residues stay in the environment."""
    P = np.array([a[2] for a in atoms])
    Q = np.array([a[2] for a in env])
    D = np.linalg.norm(P[:, None, :] - Q[None, :, :], axis=2)
    mask = D < CLASH_CUT
    res_idx = np.array([H3_TOKENS.index(a[0]) for a in atoms])
    env_key = np.array([a[0] for a in env])
    for i_res, flank in ((0, "104"), (N_RES - 1, "118")):
        rows = np.where(res_idx == i_res)[0]
        cols = np.where(env_key == flank)[0]
        if len(rows) and len(cols):
            mask[np.ix_(rows, cols)] = False
    ii, jj = np.where(mask)
    return [(atoms[i][0], env[j][0], round(float(D[i, j]), 2))
            for i, j in zip(ii, jj)]


def main(src, dst, antigen_path=None):
    lines = read_atoms(src)
    ca = {}
    for l in lines:
        if l[21] == "C" and l[12:16].strip() == "CA":
            ca[l[22:27].strip()] = np.array(
                [float(l[30:38]), float(l[38:46]), float(l[46:54])])
    A = ca["104"]
    B = ca["118"]
    u = (B - A) / np.linalg.norm(B - A)
    target_len = (N_RES + 1) * BOND

    env = [(l[22:27].strip(), l[12:16].strip(),
            np.array([float(l[30:38]), float(l[38:46]),
                      float(l[46:54])])) for l in lines]
    ag_Q = None
    if antigen_path:
        ag_Q = np.array([[float(l[30:38]), float(l[38:46]),
                          float(l[46:54])]
                         for l in read_atoms(antigen_path)])

    best = None
    N_DIR = 300
    golden = math.pi * (3 - math.sqrt(5))
    for k in range(N_DIR):
        y = 1 - 2 * (k + 0.5) / N_DIR
        rad = math.sqrt(max(0.0, 1 - y * y))
        th = golden * k
        cand = np.array([rad * math.cos(th), y, rad * math.sin(th)])
        if abs(np.dot(cand, u)) > 0.85:
            continue
        w = cand - u * np.dot(cand, u)
        w = w / np.linalg.norm(w)
        for sign, shape in ((-1, "S"), (+1, "hairpin")):
            C1, C2, d = solve_d(A, B, w, sign, target_len)
            pts, cum = curve_points(A, C1, C2, B, n=4000)
            cas = sample_equal(pts, cum, N_RES + 2)[1:-1]
            atoms = build_atoms(cas, w)
            fw_clash = nonbonded_clashes(atoms, env)
            if ag_Q is not None:
                P = np.array([a[2] for a in atoms])
                ag_d = float(np.linalg.norm(
                    P[:, None, :] - ag_Q[None, :, :], axis=2).min())
            else:
                ag_d = 1e9
            score = (len(fw_clash), -ag_d)
            if best is None or score < best[0]:
                best = (score, shape, w, d, cas, atoms, fw_clash, ag_d)
    if best is None:
        raise SystemExit("no candidate found; GATE FAILED")

    (score, shape, w, d, cas, atoms, fw_clash, ag_d) = best
    print(f"chosen shape={shape} w={np.round(w, 3)} control d={d:.2f} A")
    print(f"framework nonbonded clashes(<{CLASH_CUT}A, bonded-excluded): "
          f"{len(fw_clash)}")
    for c in fw_clash[:15]:
        print("  clash:", c)
    print(f"antigen min distance: {ag_d:.2f} A (cut {AG_MIN_CUT})")
    d_in = [np.linalg.norm(cas[i + 1] - cas[i]) for i in range(len(cas) - 1)]
    print(f"CA-CA spacing min/max: {min(d_in):.2f}/{max(d_in):.2f} A")
    print(f"anchor->first/last bridge CA: "
          f"{np.linalg.norm(cas[0] - A):.2f}/"
          f"{np.linalg.norm(cas[-1] - B):.2f} A")
    if len(fw_clash) > 0 or ag_d < AG_MIN_CUT:
        raise SystemExit("GATE FAILED: placeholder not physically valid; "
                         "not written")

    serial = 10000
    bridge = []
    for key, name, xyz in atoms:
        icode = " " if key.isdigit() else key[-1]
        num = int("".join(ch for ch in key if ch.isdigit()))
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
    print(f"GATE PASSED; bridge written: {dst} ({len(bridge)} atom rows, "
          f"{N_RES} GLY)")


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2], sys.argv[3] if len(sys.argv) > 3 else None)
