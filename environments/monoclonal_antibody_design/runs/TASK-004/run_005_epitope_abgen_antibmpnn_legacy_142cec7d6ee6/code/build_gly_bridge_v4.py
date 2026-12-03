#!/usr/bin/env python3
"""Build a compact poly-glycine H3 placeholder loop (v4: Hermite tangents).

WHY A PLACEHOLDER: The remote epitope_abgen service numbers and masks the
selected CDR itself, so an input with the H3 physically deleted fails at
preprocessing ("no masked regions resolved", job 6b044b2f8e07760a3d1b018f,
2026-11-23). The placeholder restores a numberable, maskable loop.

NON-NATIVE GUARANTEE: sequence is poly-glycine; coordinates come from a
deterministic construction seeded ONLY by masked-input geometry: the C104/
C118 anchor CAs and their own backbone N/CA/C atoms (unmasked framework),
plus framework/antigen atom positions for clash avoidance. No native H3
sequence, coordinate, or contact information is read or used. The service
masks and regenerates this loop; downstream evaluation ignores placeholder
coordinates entirely.

GEOMETRY (v4): cubic Hermite curve from C104 CA to C118 CA whose endpoint
tangents are the anchors' own backbone directions (C104: CA->C outgoing;
C118: N->CA incoming, reversed), so the placeholder exits the anchors the
way a real peptide chain would. Tangent magnitudes d1/d2 are bisected so
the curve arc length is exactly 20*3.8 A. A lateral quadratic bump along
scanned directions n (Fibonacci sphere) shapes the loop interior to dodge
the framework. The FULL rebuilt atom set (N/CA/C/O) is validated: heavy-
atom nonbonded clashes < 2.2 A vs every framework atom with only bonded-
neighbor exclusions (105-104, 117-118 peptide bonds), and >= 6 A minimum
antigen distance. Zero-clash, antigen-clear candidates are written;
otherwise the gate fails and nothing is emitted (failed attempts retained).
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


def curve_points(A, tA, B, tB, d1, d2, bump_dir, bump_mag, n=4000):
    """Cubic Hermite sampled at n points, plus a symmetric lateral bump that
    vanishes at both endpoints (sin^2(pi t) profile)."""
    C1 = A + d1 * tA
    C2 = B - d2 * tB
    ts = np.linspace(0.0, 1.0, n)[:, None]
    pts = ((1 - ts) ** 3 * A + 3 * (1 - ts) ** 2 * ts * C1
           + 3 * (1 - ts) * ts ** 2 * C2 + ts ** 3 * B)
    if bump_mag > 0:
        profile = (np.sin(math.pi * ts) ** 2) * bump_mag
        pts = pts + profile * bump_dir[None, :]
    seg = np.linalg.norm(np.diff(pts, axis=0), axis=1)
    cum = np.concatenate([[0.0], np.cumsum(seg)])
    return pts, cum


def solve_mags(A, tA, B, tB, bump_dir, bump_mag, target_len):
    """Bisect a shared tangent scale so the curve length == target_len."""
    ratio = np.linalg.norm(B - A) / 3.0
    lo, hi = 0.5, 300.0
    for _ in range(200):
        s = (lo + hi) / 2
        d1 = ratio * s
        d2 = ratio * s
        _, cum = curve_points(A, tA, B, tB, d1, d2, bump_dir, bump_mag,
                              n=400)
        if cum[-1] < target_len:
            lo = s
        else:
            hi = s
    s = (lo + hi) / 2
    return ratio * s, ratio * s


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


def build_atoms(cas, w_ref):
    atoms = []
    for i, pos in enumerate(cas):
        tang = cas[min(i + 1, N_RES - 1)] - cas[max(i - 1, 0)]
        tang = tang / np.linalg.norm(tang)
        perp = np.cross(tang, w_ref)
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
    bb = {}  # chain C backbone atoms by residue key
    for l in lines:
        if l[21] == "C":
            key = l[22:27].strip()
            name = l[12:16].strip()
            if name in ("N", "CA", "C"):
                bb.setdefault(key, {})[name] = np.array(
                    [float(l[30:38]), float(l[38:46]), float(l[46:54])])
    A = bb["104"]["CA"]
    B = bb["118"]["CA"]
    # Hermite endpoint tangents follow the peptide travel direction using
    # only the anchors' own unmasked atoms: the curve LEAVES C104 along its
    # CA->C axis (where 105's N would attach) and ARRIVES at C118 along its
    # N->CA axis (the direction 117's C would come from).
    tA = bb["104"]["C"] - A      # outgoing travel direction at C104
    tA = tA / np.linalg.norm(tA)
    tB = B - bb["118"]["N"]      # incoming travel direction at C118
    tB = tB / np.linalg.norm(tB)

    env = [(l[22:27].strip(), l[12:16].strip(),
            np.array([float(l[30:38]), float(l[38:46]),
                      float(l[46:54])])) for l in lines]
    ag_Q = None
    if antigen_path:
        ag_Q = np.array([[float(l[30:38]), float(l[38:46]),
                          float(l[46:54])]
                         for l in read_atoms(antigen_path)])

    target_len = (N_RES + 1) * BOND
    u = (B - A) / np.linalg.norm(B - A)
    best = None
    N_DIR = 200
    golden = math.pi * (3 - math.sqrt(5))
    for k in range(N_DIR):
        y = 1 - 2 * (k + 0.5) / N_DIR
        rad = math.sqrt(max(0.0, 1 - y * y))
        th = golden * k
        nvec = np.array([rad * math.cos(th), y, rad * math.sin(th)])
        # bump must be orthogonal to the chord to lift the interior
        nvec = nvec - u * np.dot(nvec, u)
        if np.linalg.norm(nvec) < 1e-6:
            continue
        nvec = nvec / np.linalg.norm(nvec)
        for bump_mag in (0.0, 3.0, 6.0, 9.0, 12.0, 15.0):
            d1, d2 = solve_mags(A, tA, B, tB, nvec, bump_mag, target_len)
            pts, cum = curve_points(A, tA, B, tB, d1, d2, nvec, bump_mag)
            cas = sample_equal(pts, cum, N_RES + 2)[1:-1]
            # chain integrity: consecutive CA spacing within peptide bounds
            step = np.linalg.norm(np.diff(cas, axis=0), axis=1)
            if step.min() < 2.8 or step.max() > 4.2:
                continue
            w_ref = np.cross(tA, tB)
            w_ref = w_ref / np.linalg.norm(w_ref)
            atoms = build_atoms(cas, w_ref)
            fw_clash = nonbonded_clashes(atoms, env)
            P = np.array([a[2] for a in atoms])
            ag_d = (float(np.linalg.norm(P[:, None, :] - ag_Q[None, :, :],
                                         axis=2).min())
                    if ag_Q is not None else 1e9)
            score = (len(fw_clash), -ag_d)
            if best is None or score < best[0]:
                best = (score, nvec, bump_mag, cas, atoms, fw_clash, ag_d)
    if best is None:
        raise SystemExit("no candidate found; GATE FAILED")

    (score, nvec, bump_mag, cas, atoms, fw_clash, ag_d) = best
    print(f"chosen bump dir={np.round(nvec, 3)} magnitude={bump_mag:.1f} A")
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
    ext = np.linalg.norm(cas - (A + B) / 2, axis=1).max()
    print(f"max loop extent from anchor midpoint: {ext:.2f} A")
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
