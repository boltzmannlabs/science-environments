#!/usr/bin/env python3
"""Build a compact poly-glycine H3 placeholder loop (v6: trace + repair).

WHY A PLACEHOLDER: The remote epitope_abgen service numbers and masks the
selected CDR itself, so an input with the H3 physically deleted fails at
preprocessing ("no masked regions resolved", job 6b044b2f8e07760a3d1b018f,
2026-11-23). The placeholder restores a numberable, maskable loop.

NON-NATIVE GUARANTEE: sequence is poly-glycine; coordinates come from a
deterministic construction seeded ONLY by masked-input geometry: the C104/
C118 anchor CAs, their own unmasked N/CA/C atoms, and framework/antigen
atom positions. No native H3 sequence, coordinate, or contact information
is read or used. The service masks and regenerates this loop; downstream
evaluation ignores placeholder coordinates entirely.

METHOD (v6): cubic Hermite trace with endpoint tangents from the anchors'
own peptide travel directions and a scanned lateral bump (the v4 shape
family that achieved zero framework clashes), followed by a vectorized
repair relaxation that fixes chain geometry:
  - strong consecutive-CA springs (3.8 A) and anchor springs
  - INTRA-loop non-adjacent soft-sphere repulsion (the missing force in
    earlier attempts; prevents self-crossing)
  - framework soft-sphere repulsion (3.6 A) and a 6 A antigen floor
  - mild attachment to the initial trace (keeps the clash-free shape)
The FULL rebuilt atom set (N/CA/C/O per residue) is then validated:
heavy-atom nonbonded clashes < 2.2 A vs every framework atom with only
bonded-neighbor exclusions (105-104, 117-118 peptide bonds), consecutive
CA spacing within [2.8, 4.2] A, anchors within [2.8, 4.2] A, and >= 6 A
minimum antigen distance. Zero-clash, chain-sound, antigen-clear loops are
written; otherwise the gate fails and nothing is emitted (failed attempts
retained under failed_versions/).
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
STEPS = 800
DT = 0.08


def read_atoms(path):
    return [line for line in open(path) if line.startswith("ATOM")]


def fmt(serial, name, resn, chain, num, icode, xyz):
    return (f"ATOM  {serial:5d} {name:>4s} {resn:>3s} {chain}{num:4d}{icode:1s}   "
            f"{xyz[0]:8.3f}{xyz[1]:8.3f}{xyz[2]:8.3f}"
            f"{1.0:6.2f}{0.0:6.2f}\n")


def hermite_trace(A, tA, B, tB, nvec, bump_mag, n_pts):
    """Cubic Hermite from A to B with a sin^2 lateral bump; tangent scale
    bisected so arc length = (N_RES+1)*BOND; returns n_pts CA candidates."""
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
        if np.linalg.norm(np.diff(pts, axis=0), axis=1).sum() \
                < (N_RES + 1) * BOND:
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


def relax(cas, trace, A, B, fw_local, ag_Q):
    """Vectorized repair relaxation from an initial trace."""
    cas = cas.copy()
    anchor_pts = np.concatenate([[A], trace, [B]])  # 21 incl. anchors
    for step_i in range(STEPS):
        grad = np.zeros_like(cas)
        # consecutive-CA springs (strong)
        d = cas[1:] - cas[:-1]
        r = np.linalg.norm(d, axis=1, keepdims=True)
        fv = (BOND - r) / np.maximum(r, 1e-6) * d * 5.0
        grad[1:] += fv
        grad[:-1] -= fv
        # anchor springs (strong)
        for idx, anchor in ((0, A), (N_RES - 1, B)):
            d = cas[idx] - anchor
            r = np.linalg.norm(d)
            grad[idx] += (BOND - r) / max(r, 1e-6) * d * 10.0
        # intra-loop non-adjacent repulsion (soft sphere 3.2 A)
        D = cas[:, None, :] - cas[None, :, :]
        dist = np.linalg.norm(D, axis=2)
        adj = np.abs(np.arange(N_RES)[:, None] - np.arange(N_RES)[None, :])
        mask = (dist < 3.2) & (adj >= 2)
        if mask.any():
            mag = np.where(mask, (3.2 - dist) * 2.0, 0.0) / \
                np.maximum(dist, 1e-6)
            grad += (mag.sum(axis=1)[:, None] * 0 +
                     (mag[:, :, None] * D).sum(axis=1))
        # framework repulsion (3.6 A soft sphere)
        Df = cas[:, None, :] - fw_local[None, :, :]
        distf = np.linalg.norm(Df, axis=2)
        nearf = distf < 3.6
        if nearf.any():
            magf = np.where(nearf, (3.6 - distf) * 1.0, 0.0) / \
                np.maximum(distf, 1e-6)
            grad += (magf[:, :, None] * Df).sum(axis=1)
        # antigen 6 A floor
        if ag_Q is not None:
            Dg = cas[:, None, :] - ag_Q[None, :, :]
            distg = np.linalg.norm(Dg, axis=2)
            nearg = distg < AG_MIN_CUT
            if nearg.any():
                magg = np.where(nearg, (AG_MIN_CUT - distg) * 1.0, 0.0) / \
                    np.maximum(distg, 1e-6)
                grad += (magg[:, :, None] * Dg).sum(axis=1)
        # mild attachment to the initial trace (preserve clash-free shape)
        grad += 0.05 * (trace - cas)
        # interior smoothing toward neighbor midpoints
        if N_RES > 2:
            target = 0.5 * (cas[2:] + cas[:-2])
            grad[1:-1] += 0.02 * (target - cas[1:-1])
        cas = cas + DT * grad / N_RES
        # every 100 steps, hard-project consecutive distances toward BOND
        if step_i % 100 == 99:
            d = cas[1:] - cas[:-1]
            r = np.linalg.norm(d, axis=1, keepdims=True)
            cas[1:] = cas[:-1] + d / np.maximum(r, 1e-6) * \
                (0.5 * r + 0.5 * BOND)
    return cas


def shake(cas, A, B, sweeps=60):
    """Constraint projection: walk the chain sequentially from the anchored
    first residue; each next CA is placed on the sphere of radius BOND around
    its predecessor, in the direction it already lies (minimal movement).
    The first residue is pinned to distance BOND from anchor A; after the
    forward pass the last residue's residual distance to B is absorbed by
    re-running the walk from B backward. Deterministic and stable."""
    cas = cas.copy()
    for sweep in range(sweeps):
        if sweep % 2 == 0:
            # pin first residue to anchor A
            d = cas[0] - A
            r = np.linalg.norm(d)
            if r > 1e-6:
                cas[0] = A + d / r * BOND
            # forward pass
            for i in range(N_RES - 1):
                d = cas[i + 1] - cas[i]
                r = np.linalg.norm(d)
                if r > 1e-6:
                    cas[i + 1] = cas[i] + d / r * BOND
        else:
            # pin last residue to anchor B
            d = cas[-1] - B
            r = np.linalg.norm(d)
            if r > 1e-6:
                cas[-1] = B + d / r * BOND
            # backward pass
            for i in range(N_RES - 1, 0, -1):
                d = cas[i - 1] - cas[i]
                r = np.linalg.norm(d)
                if r > 1e-6:
                    cas[i - 1] = cas[i] + d / r * BOND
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


def gate_report(cas, atoms, env, fw_clash, ag_d, A, B):
    step = np.linalg.norm(np.diff(cas, axis=0), axis=1)
    print(f"framework nonbonded clashes(<{CLASH_CUT}A, bonded-excluded): "
          f"{len(fw_clash)}")
    for c in fw_clash[:10]:
        print("  clash:", c)
    print(f"antigen min distance: {ag_d:.2f} A (cut {AG_MIN_CUT})")
    print(f"CA-CA spacing min/max: {step.min():.2f}/{step.max():.2f} A")
    print(f"anchor->first/last bridge CA: "
          f"{np.linalg.norm(cas[0] - A):.2f}/"
          f"{np.linalg.norm(cas[-1] - B):.2f} A")
    # intra-loop self min (non-adjacent)
    D = np.linalg.norm(cas[:, None, :] - cas[None, :, :], axis=2)
    adj = np.abs(np.arange(N_RES)[:, None] - np.arange(N_RES)[None, :])
    self_min = D[(adj >= 2)].min()
    print(f"intra-loop non-adjacent CA min: {self_min:.2f} A")
    return step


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
    tA = bb["104"]["C"] - A
    tA = tA / np.linalg.norm(tA)
    tB = B - bb["118"]["N"]
    tB = tB / np.linalg.norm(tB)

    env = [(l[22:27].strip(), l[12:16].strip(),
            np.array([float(l[30:38]), float(l[38:46]),
                      float(l[46:54])])) for l in lines]
    fw_P = np.array([a[2] for a in env])
    local_mask = ((np.linalg.norm(fw_P - A, axis=1) < 15.0)
                  | (np.linalg.norm(fw_P - B, axis=1) < 15.0))
    fw_local = fw_P[local_mask]
    ag_Q = None
    if antigen_path:
        ag_Q = np.array([[float(l[30:38]), float(l[38:46]),
                          float(l[46:54])]
                         for l in read_atoms(antigen_path)])

    u = (B - A) / np.linalg.norm(B - A)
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
        for bump_mag in (8.0, 12.0, 15.0):
            trace = hermite_trace(A, tA, B, tB, nvec, bump_mag,
                                  N_RES + 2)[1:-1]
            if trace.shape[0] != N_RES:
                continue
            cas = relax(trace.copy(), trace, A, B, fw_local, ag_Q)
            cas = shake(cas, A, B)
            step = np.linalg.norm(np.diff(cas, axis=0), axis=1)
            a0 = np.linalg.norm(cas[0] - A)
            a1 = np.linalg.norm(cas[-1] - B)
            if not (2.8 <= a0 <= 4.2 and 2.8 <= a1 <= 4.2
                    and 2.8 <= step.min() and step.max() <= 4.2):
                continue
            # intra-loop self min (non-adjacent) >= 3.0 A
            D = np.linalg.norm(cas[:, None, :] - cas[None, :, :], axis=2)
            adj = np.abs(np.arange(N_RES)[:, None] - np.arange(N_RES)[None, :])
            if D[adj >= 2].min() < 3.0:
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
          f"(trace + repair relaxation)")
    step = gate_report(cas, atoms, env, fw_clash, ag_d, A, B)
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
