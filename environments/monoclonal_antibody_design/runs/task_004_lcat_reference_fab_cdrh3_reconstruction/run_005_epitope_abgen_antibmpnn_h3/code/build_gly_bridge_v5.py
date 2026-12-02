#!/usr/bin/env python3
"""Build a compact poly-glycine H3 placeholder loop (v5: Hermite + relax).

WHY A PLACEHOLDER: The remote epitope_abgen service numbers and masks the
selected CDR itself, so an input with the H3 physically deleted fails at
preprocessing ("no masked regions resolved", job 6b044b2f8e07760a3d1b018f,
2026-11-23). The placeholder restores a numberable, maskable loop.

NON-NATIVE GUARANTEE: sequence is poly-glycine; coordinates come from a
deterministic construction seeded ONLY by masked-input geometry: the C104/
C118 anchor CAs and their own unmasked N/CA/C atoms, plus framework/antigen
atom positions for clash avoidance. No native H3 sequence, coordinate, or
contact information is read or used. The service masks and regenerates this
loop; downstream evaluation ignores placeholder coordinates entirely.

METHOD (v5): cubic Hermite initialization (endpoint tangents from the
anchors' own peptide travel directions; lateral bump directions scanned on
a Fibonacci sphere), followed by deterministic overdamped relaxation:
  - springs: consecutive CA-CA pulled to 3.8 A
  - anchors: first/last CA pulled to 3.8 A from C104/C118 CA
  - repulsion: soft-sphere push away from every framework/antigen atom
    within 6 A (antigen additionally weighted to respect the 6 A floor)
  - smoothness: small persistence term on consecutive directions
The FULL rebuilt atom set (N/CA/C/O per residue) is then validated:
heavy-atom nonbonded clashes < 2.2 A vs every framework atom with only
bonded-neighbor exclusions (105-104, 117-118 peptide bonds), consecutive
CA spacing within [2.8, 4.2] A, and >= 6 A minimum antigen distance.
Zero-clash, antigen-clear, chain-sound loops are written; otherwise the
gate fails and nothing is emitted (all failed attempts retained).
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
STEPS = 600
DT = 0.2


def read_atoms(path):
    return [line for line in open(path) if line.startswith("ATOM")]


def fmt(serial, name, resn, chain, num, icode, xyz):
    return (f"ATOM  {serial:5d} {name:>4s} {resn:>3s} {chain}{num:4d}{icode:1s}   "
            f"{xyz[0]:8.3f}{xyz[1]:8.3f}{xyz[2]:8.3f}"
            f"{1.0:6.2f}{0.0:6.2f}\n")


def hermite_init(A, tA, B, tB, nvec, bump_mag, n_pts):
    ratio = np.linalg.norm(B - A) / 3.0
    lo, hi = 0.5, 300.0
    for _ in range(200):
        s = (lo + hi) / 2
        C1 = A + ratio * s * tA
        C2 = B - ratio * s * tB
        ts = np.linspace(0.0, 1.0, 400)[:, None]
        pts = ((1 - ts) ** 3 * A + 3 * (1 - ts) ** 2 * ts * C1
               + 3 * (1 - ts) * ts ** 2 * C2 + ts ** 3 * B)
        if bump_mag > 0:
            pts = pts + (np.sin(math.pi * ts) ** 2) * bump_mag * nvec[None, :]
        seg = np.linalg.norm(np.diff(pts, axis=0), axis=1).sum()
        if seg < (N_RES + 1) * BOND:
            lo = s
        else:
            hi = s
    s = (lo + hi) / 2
    C1 = A + ratio * s * tA
    C2 = B - ratio * s * tB
    ts = np.linspace(0.0, 1.0, n_pts)[:, None]
    pts = ((1 - ts) ** 3 * A + 3 * (1 - ts) ** 2 * ts * C1
           + 3 * (1 - ts) * ts ** 2 * C2 + ts ** 3 * B)
    if bump_mag > 0:
        pts = pts + (np.sin(math.pi * ts) ** 2) * bump_mag * nvec[None, :]
    return pts


def relax(cas, A, B, fw_P, ag_Q):
    cas = cas.copy()
    for _ in range(STEPS):
        grad = np.zeros_like(cas)
        # springs between consecutive CAs
        d = cas[1:] - cas[:-1]
        r = np.linalg.norm(d, axis=1, keepdims=True)
        f = (BOND - r) / np.maximum(r, 1e-6)
        fv = f * d
        grad[1:] += fv
        grad[:-1] -= fv
        # anchor springs
        for idx, anchor in ((0, A), (N_RES - 1, B)):
            d = cas[idx] - anchor
            r = np.linalg.norm(d)
            grad[idx] += (BOND - r) / max(r, 1e-6) * d
        # repulsion from framework atoms (soft sphere, radius 3.6),
        # fully vectorized over all framework atoms at once
        D = cas[:, None, :] - fw_P[None, :, :]        # (N_RES, n_fw, 3)
        dist = np.linalg.norm(D, axis=2)              # (N_RES, n_fw)
        near = dist < 3.6
        if near.any():
            mag = np.where(near, (3.6 - dist) * 0.5, 0.0) / np.maximum(dist, 1e-6)
            grad += (mag[:, :, None] * D).sum(axis=1)
        # stronger antigen floor (6 A), vectorized
        if ag_Q is not None:
            Dg = cas[:, None, :] - ag_Q[None, :, :]
            distg = np.linalg.norm(Dg, axis=2)
            nearg = distg < AG_MIN_CUT
            if nearg.any():
                magg = (np.where(nearg, (AG_MIN_CUT - distg) * 0.5, 0.0)
                        / np.maximum(distg, 1e-6))
                grad += (magg[:, :, None] * Dg).sum(axis=1)
        # gentle persistence (smoothness): pull each interior CA toward the
        # midpoint of its neighbors (straightening term)
        if N_RES > 2:
            target = 0.5 * (cas[2:] + cas[:-2])
            grad[1:-1] += 0.02 * (target - cas[1:-1])
        cas = cas + DT * grad / N_RES
    return cas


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
    bb = {}
    for l in lines:
        if l[21] == "C":
            key = l[22:27].strip()
            name = l[12:16].strip()
            if name in ("N", "CA", "C"):
                bb.setdefault(key, {})[name] = np.array(
                    [float(l[30:38]), float(l[38:46]), float(l[46:54])])
    A = bb["104"]["CA"]
    B = bb["118"]["CA"]
    tA = (bb["104"]["C"] - A)
    tA = tA / np.linalg.norm(tA)
    tB = (B - bb["118"]["N"])
    tB = tB / np.linalg.norm(tB)

    env = [(l[22:27].strip(), l[12:16].strip(),
            np.array([float(l[30:38]), float(l[38:46]),
                      float(l[46:54])])) for l in lines]
    fw_P = np.array([a[2] for a in env])
    ag_Q = None
    if antigen_path:
        ag_Q = np.array([[float(l[30:38]), float(l[38:46]),
                          float(l[46:54])]
                         for l in read_atoms(antigen_path)])

    u = (B - A) / np.linalg.norm(B - A)
    # local environment: only framework atoms within 15 A of either anchor
    # (a 19-res loop cannot reach farther); validation still uses ALL atoms
    local_mask = (np.linalg.norm(fw_P - A, axis=1) < 15.0) | \
                 (np.linalg.norm(fw_P - B, axis=1) < 15.0)
    fw_local = fw_P[local_mask]
    best = None
    N_DIR = 40
    golden = math.pi * (3 - math.sqrt(5))
    for k in range(N_DIR):
        y = 1 - 2 * (k + 0.5) / N_DIR
        rad = math.sqrt(max(0.0, 1 - y * y))
        th = golden * k
        nvec = np.array([rad * math.cos(th), y, rad * math.sin(th)])
        nvec = nvec - u * np.dot(nvec, u)
        if np.linalg.norm(nvec) < 1e-6:
            continue
        nvec = nvec / np.linalg.norm(nvec)
        for bump_mag in (4.0, 8.0, 12.0):
            cas0 = hermite_init(A, tA, B, tB, nvec, bump_mag, N_RES + 2)[1:-1]
            if cas0.shape[0] != N_RES:
                continue
            cas = relax(cas0, A, B, fw_local, ag_Q)
            step = np.linalg.norm(np.diff(cas, axis=0), axis=1)
            if step.min() < 2.8 or step.max() > 4.2:
                continue
            a0 = np.linalg.norm(cas[0] - A)
            a1 = np.linalg.norm(cas[-1] - B)
            if not (2.8 <= a0 <= 4.2 and 2.8 <= a1 <= 4.2):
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
            if len(fw_clash) == 0 and ag_d >= AG_MIN_CUT:
                break
        if best is not None and best[0][0] == 0 and best[-1] >= AG_MIN_CUT:
            break
    if best is None:
        raise SystemExit("no candidate found; GATE FAILED")

    (score, nvec, bump_mag, cas, atoms, fw_clash, ag_d) = best
    print(f"chosen bump dir={np.round(nvec, 3)} magnitude={bump_mag:.1f} A "
          f"(after relaxation)")
    print(f"framework nonbonded clashes(<{CLASH_CUT}A, bonded-excluded): "
          f"{len(fw_clash)}")
    for c in fw_clash[:15]:
        print("  clash:", c)
    print(f"antigen min distance: {ag_d:.2f} A (cut {AG_MIN_CUT})")
    step = np.linalg.norm(np.diff(cas, axis=0), axis=1)
    print(f"CA-CA spacing min/max: {step.min():.2f}/{step.max():.2f} A")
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
